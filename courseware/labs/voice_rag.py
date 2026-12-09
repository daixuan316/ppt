"""
本地语音知识问答系统（全离线）

    麦克风 → 语音识别 → 向量检索 → 本地大模型 → 文字回答（可选语音播报）

依赖：pywhispercpp、sounddevice、soundfile、numpy、sentence-transformers、pypdf
模型：models/ggml-base.bin（语音）、models/bge-small-zh-v1.5（向量）、Ollama 里的 qwen3:0.6b

用法：
    python labs\\voice_rag.py --ingest rag\\docs          # ① 建索引（改资料后重跑）
    python labs\\voice_rag.py --ask "我们班周几上AI课"      # ② 文字提问
    python labs\\voice_rag.py --mic                       # ③ 语音提问（对麦克风说话）
    python labs\\voice_rag.py --simulate 提问.wav          # ④ 用音频文件模拟提问（彩排）
    python labs\\voice_rag.py --mic --speak                # ⑤ 语音提问 + 语音回答

课堂话术：
    "它只回答资料里有的东西。资料里没有，它就说不出来 —— 这就是 RAG 和直接问模型的区别。"
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "labs" else HERE
MODELS = ROOT / "models"
RAG = ROOT / "rag"
INDEX = RAG / "index.json"
VECTORS = RAG / "vectors.npy"
EMBED_DIR = MODELS / "bge-small-zh-v1.5"
ONNX_DIR = MODELS / "bge-small-zh-onnx"
# 绿色版会用 env 指向包内的便携 Ollama（默认还是本机 11434）
OLLAMA = os.environ.get("VOICE_RAG_OLLAMA", "http://127.0.0.1:11434")

# 控制台可能是 GBK，遇到无法编码的字符不要崩
try:
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

# 中文小资料：块太大反而稀释语义，200 字左右最稳（一个知识点一块）
CHUNK_SIZE = 200      # 每块多少字
CHUNK_OVERLAP = 40    # 相邻块重叠多少字

PROMPT = """你是班级助教。下面是班级资料，请据此回答学生的问题。

要求：
1. 先从【资料】里原样摘出一句最相关的句子，写在"依据："后面。
2. 再根据这句依据回答，写在"回答："后面，不超过两句话，用口语化的中文。
3. 如果【资料】里完全没有相关内容，只输出一行：资料里没有相关说明

【资料】
{context}

【问题】{question}
"""


# ============================================================
#  文档读入与切块
# ============================================================
def read_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            print(f"[!] 跳过 {path.name}：需要 pypdf（pip install pypdf）")
            return ""
        reader = PdfReader(str(path))
        return "\n".join((p.extract_text() or "") for p in reader.pages)
    for enc in ("utf-8", "gbk", "utf-16"):
        try:
            return path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return ""


def load_docs(target: Path):
    files = []
    if target.is_dir():
        for pat in ("*.md", "*.txt", "*.pdf", "*.csv"):
            files.extend(sorted(target.glob(pat)))
    elif target.exists():
        files = [target]
    docs = []
    for f in files:
        text = read_file(f)
        if text.strip():
            docs.append({"source": f.name, "text": text})
    return docs


def chunk_text(text: str, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """按标题分段：一个知识点一块；超长的段再按字数切开。

    中文小资料如果整段硬切，会把"课程安排"和"体育课"混进同一块，
    检索时就容易张冠李戴 —— 先按 ## 标题切，语义最干净。
    """
    lines = text.replace("\r\n", "\n").split("\n")
    sections, cur = [], []
    for ln in lines:
        if ln.lstrip().startswith("#") and cur:
            sections.append("\n".join(cur).strip())
            cur = [ln]
        else:
            cur.append(ln)
    if cur:
        sections.append("\n".join(cur).strip())
    sections = [s for s in sections if s]

    # 段内再按空行切：一个知识点一块，并把标题补回去，避免"周二下午"丢了上下文
    chunks = []
    for sec in sections:
        lines = sec.split("\n")
        heading = lines[0].lstrip("# ").strip() if lines[0].startswith("#") else ""
        body = "\n".join(lines[1:]).strip() if heading else sec
        paras = [p.strip() for p in body.split("\n\n") if p.strip()]
        if not paras:
            paras = [body]
        # 节内把短段落合并到 ~180 字：一个知识点的上下文别被拆散
        #（拆太碎会出现"请假流程"只检索到"紧急情况"那一句的情况）
        buf = ""
        for p in paras:
            p = p.replace("\n", " ").replace("**", "").replace("##", "").strip()
            if not p:
                continue
            if len(p) > size * 1.5:              # 超长段落单独切
                if buf:
                    chunks.append(f"【{heading}】{buf}" if heading else buf)
                    buf = ""
                start = 0
                while start < len(p):
                    piece = p[start:start + size]
                    chunks.append(f"【{heading}】{piece}" if heading else piece)
                    start += max(1, size - overlap)
                continue
            if buf and len(buf) + len(p) > 180:
                chunks.append(f"【{heading}】{buf}" if heading else buf)
                buf = p
            else:
                buf = (buf + " " + p).strip() if buf else p
        if buf:
            chunks.append(f"【{heading}】{buf}" if heading else buf)
    return chunks


# ============================================================
#  向量与索引
# ============================================================
_embedder = None


class OnnxEmbedder:
    """和 sentence_transformers 同接口的轻量实现。

    学生机器上不该为了算个向量装 240MB 的 torch：ONNX 版只用
    onnxruntime + tokenizers（约 50MB），输出与 torch 版逐位一致（实测误差 0.000000）。
    """

    def __init__(self, d: Path):
        import onnxruntime as ort
        from tokenizers import Tokenizer

        self.tk = Tokenizer.from_file(str(d / "tokenizer.json"))
        self.tk.enable_truncation(max_length=512)
        self.tk.enable_padding(pad_id=0, pad_token="[PAD]")
        self.sess = ort.InferenceSession(str(d / "model.onnx"),
                                         providers=["CPUExecutionProvider"])

    def encode(self, texts, normalize_embeddings=True, batch_size=32,
               show_progress_bar=False, **kwargs):
        out = []
        for i in range(0, len(texts), batch_size):
            batch = list(texts[i:i + batch_size])
            es = self.tk.encode_batch(batch)          # 批量才能自动 pad
            ids = np.array([e.ids for e in es], dtype=np.int64)
            mask = np.array([e.attention_mask for e in es], dtype=np.int64)
            out.append(self.sess.run(None, {"input_ids": ids, "attention_mask": mask})[0])
        vecs = np.vstack(out).astype(np.float32)
        if normalize_embeddings:
            vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)
        return vecs


def get_embedder():
    global _embedder
    if _embedder is None:
        if ONNX_DIR.exists() and (ONNX_DIR / "model.onnx").exists():
            print("  加载向量模型 bge-small-zh（ONNX，无需 torch）...")
            t0 = time.time()
            _embedder = OnnxEmbedder(ONNX_DIR)
            _embedder.encode(["预热"], normalize_embeddings=True)
            print(f"  完成（{time.time() - t0:.1f}s）")
            return _embedder
        if not EMBED_DIR.exists():
            print(f"[X] 找不到向量模型：{EMBED_DIR}")
            print("    先运行： python tools\\get-embedding-model.py")
            raise SystemExit(1)
        from sentence_transformers import SentenceTransformer
        print(f"  加载向量模型 bge-small-zh-v1.5 ...")
        t0 = time.time()
        _embedder = SentenceTransformer(str(EMBED_DIR), device="cpu")
        _embedder.encode(["预热"], normalize_embeddings=True, show_progress_bar=False)
        print(f"  完成（{time.time() - t0:.1f}s）")
    return _embedder


def cmd_ingest(target: Path):
    docs = load_docs(target)
    if not docs:
        print(f"[X] {target} 里没有可读的 .md/.txt/.pdf")
        return 1
    print(f"  读到 {len(docs)} 个文件：")
    for d in docs:
        print(f"    - {d['source']}  {len(d['text'])} 字")

    chunks = []
    for d in docs:
        for i, c in enumerate(chunk_text(d["text"])):
            chunks.append({"source": d["source"], "idx": i, "text": c})
    print(f"\n  切成 {len(chunks)} 块（每块约 {CHUNK_SIZE} 字，重叠 {CHUNK_OVERLAP} 字）")

    emb = get_embedder()
    t0 = time.time()
    vecs = emb.encode([c["text"] for c in chunks], normalize_embeddings=True,
                      batch_size=32, show_progress_bar=False)
    RAG.mkdir(exist_ok=True)
    np.save(VECTORS, vecs.astype(np.float32))
    INDEX.write_text(json.dumps(chunks, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  向量维度 {vecs.shape[1]}，用时 {time.time() - t0:.1f}s")
    print(f"  已保存：{INDEX.relative_to(ROOT)}、{VECTORS.relative_to(ROOT)}")
    return 0


def load_index():
    if not INDEX.exists() or not VECTORS.exists():
        print("[X] 还没有索引。先运行： python labs\\voice_rag.py --ingest rag\\docs")
        return None, None
    chunks = json.loads(INDEX.read_text(encoding="utf-8"))
    vecs = np.load(VECTORS)
    return chunks, vecs


def build_asr_prompt(chunks) -> str:
    """从知识库标题自动生成识别词表 —— 显著减少"班/般""星期/心期"这类同音错。

    实测：不带词表 "我们班星期几…" → "我们般心期几…"；带词表后完全正确。
    """
    base = ("以下是普通话的句子。可能是关于课程表、星期几、几点、在哪里、怎么办、"
            "成绩、社团、请假、图书馆、食堂的提问。")
    keys = []
    for c in chunks:
        m = re.match(r"【(.+?)】", c["text"])
        if not m:
            continue
        k = re.sub(r"^[一二三四五六七八九十]+、", "", m.group(1)).strip()
        if k and k not in keys:
            keys.append(k)
    if keys:
        base += "相关主题：" + "、".join(keys[:10]) + "。"
    return base


def retrieve(question, chunks, vecs, topk=3):
    emb = get_embedder()
    q = emb.encode([question], normalize_embeddings=True, show_progress_bar=False)[0]
    scores = vecs @ q
    order = np.argsort(-scores)[:topk]
    return [(float(scores[i]), chunks[i]) for i in order]


def best_sentence(text: str, question: str, limit=70) -> str:
    """从检索到的块里挑出跟问题最相关的一句 —— 模型答不出时用它兜底。"""
    import re
    sents = [s.strip() for s in re.split(r"[。！？\n]", text) if len(s.strip()) > 4]
    if not sents:
        return text[:limit]
    q = set(question)
    best = max(sents, key=lambda s: len(q & set(s)))
    return best[:limit]


def _bigrams(s: str):
    s = "".join(ch for ch in s if ch.isalnum())
    return {s[i:i + 2] for i in range(len(s) - 1)}


NO_INFO_PAT = ("没有相关说明", "没提到", "没有提到", "未提及", "没有相关信息",
               "无法回答", "资料里没有", "资料中没有", "没有说明", "没有明确",
               "未说明", "无相关")


def clean_answer(text: str) -> str:
    """去掉思考块、markdown 星号，以及开头那句多余的"资料里没提到"。"""
    t = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    t = t.replace("**", "").replace("##", "").strip()
    parts = re.split(r"(?<=[。！？])", t)
    if len(parts) > 1 and any(p in parts[0] for p in NO_INFO_PAT):
        rest = "".join(parts[1:]).strip()
        if len(rest) >= 4:            # 后面确实还有内容才丢第一句
            t = rest
    return t


def parse_answer(text: str):
    """把"依据：… / 回答：…"拆开。模型没按格式写就把整段当回答。"""
    t = (text or "").strip()
    if not t:
        return "", ""
    ev = ""
    m_ev = re.search(r"依据[：:]\s*(.+?)(?=\n*回答[：:]|$)", t, re.S)
    if m_ev:
        ev = m_ev.group(1).strip().strip('"“”')
    m_ans = re.search(r"回答[：:]\s*(.+)", t, re.S)
    if m_ans:
        return m_ans.group(1).strip(), ev
    return t, ev


def is_no_info(text: str) -> bool:
    t = text.strip()
    return len(t) <= 30 and any(p in t for p in NO_INFO_PAT)


def tidy(text: str) -> str:
    """去掉检索块前面的【标题】前缀，显示更干净。"""
    return re.sub(r"^【[^】]*】\s*", "", (text or "").strip())


def has_lexical_evidence(question: str, sentence: str) -> bool:
    """问题与原文至少共享一个有意义的二元组，才允许"引用兜底"。

    否则会出现：问"食堂几点开饭"，它也把"人工智能课安排在周二"糊上来。
    """
    return len(_bigrams(question) & _bigrams(sentence)) >= 1


def is_grounded(answer: str, context: str) -> bool:
    """答案有没有落在资料上 —— 防"睁眼说瞎话"。

    实测：问"食堂几点开饭"，模型会编出"食堂一般在早上7点开饭"。
    两道检查：
      ① 答案里的中文二元组至少 22% 在资料中出现过；
      ② 答案里的数字必须都在资料里出现过（编时间/金额最容易露马脚）。
    """
    ab, cb = _bigrams(answer), _bigrams(context)
    if not ab:
        return False
    if len(ab & cb) / len(ab) < 0.22:
        return False
    if set(re.findall(r"\d+", answer)) - set(re.findall(r"\d+", context)):
        return False
    return True


# ============================================================
#  本地大模型
# ============================================================
def llm(prompt: str, model="qwen3:0.6b", think=False, timeout=180) -> str:
    import urllib.error
    import urllib.request

    if not think:
        prompt = prompt.rstrip() + " /no_think"
    body = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        # 0.6B 采样太随机会出现"同一问题一次答一次不答"，RAG 场景压到 0.2
        "options": {"temperature": 0.2, "top_p": 0.9},
    }).encode("utf-8")
    req = urllib.request.Request(f"{OLLAMA}/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.load(r)
        text = data.get("response", "")
        # 去掉思考块
        import re
        text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
        return text.strip()
    except urllib.error.URLError as e:
        print(f"[X] 连不上 Ollama（{OLLAMA}）：{e}")
        print("    请先打开 Ollama 桌面程序，并确认模型已导入： ollama list")
        return ""
    except Exception as e:
        print(f"[X] 生成失败：{e}")
        return ""


# ============================================================
#  问答主流程
# ============================================================
def answer(question: str, chunks, vecs, topk=3, model="qwen3:0.6b",
           min_score=0.38, think=False, show_sources=True):
    """返回 (回答, 命中的资料列表)。"""
    t0 = time.time()
    hits = retrieve(question, chunks, vecs, topk)
    t_ret = time.time() - t0

    best = hits[0][0] if hits else 0.0
    if show_sources:
        print(f"\n  〔检索〕{t_ret:.2f}s，最高相似度 {best:.2f}")
        for i, (sc, c) in enumerate(hits):
            digest = c["text"].replace("\n", " ")[:52]
            print(f"    [{i + 1}] {sc:.3f}  {c['source']}#{c['idx']}  {digest}…")

    if not hits or best < min_score:
        return "资料里没有相关说明。", hits, ""

    context = "\n".join(f"[{i + 1}] {c['text']}" for i, (_, c) in enumerate(hits))
    t0 = time.time()
    resp = llm(PROMPT.format(context=context, question=question), model=model, think=think)
    print(f"  〔生成〕{time.time() - t0:.1f}s")

    resp = clean_answer(resp) if resp else resp
    ans, evidence = parse_answer(resp)

    # 答案脱离资料（编时间、编地点）→ 当作"没有"，宁可不说也不给假答案
    if ans and not is_no_info(ans) and not is_grounded(ans, context):
        return "资料里没有相关说明。", hits, ""

    # 小模型有时抓不住（比如要把"周末 9:00–17:00"理解成"开门"）。
    # 这时别让它糊弄过去，直接把检索到的原文摆出来 —— 课堂上也正好讲"引用"。
    if (not ans or is_no_info(ans)) and best >= 0.5:
        src = hits[0][1]
        sent = best_sentence(src["text"], question)
        if has_lexical_evidence(question, sent):
            return f"（模型没把握，资料原文：{sent}）", hits, sent

    return (ans or "资料里没有相关说明。"), hits, evidence


def speak(text: str):
    """用 Windows 自带的中文语音播报（离线，不需要联网）。"""
    tmp = Path(tempfile.gettempdir()) / "vrag_tts.txt"
    tmp.write_text(text, encoding="utf-8")
    ps = (
        "Add-Type -AssemblyName System.Speech;"
        "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer;"
        "try{ $v=$s.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -eq 'zh-CN' } | Select-Object -First 1;"
        "     if($v){ $s.SelectVoice($v.VoiceInfo.Name) } }catch{};"
        "$s.Rate=1;"
        f"$t=Get-Content -Raw -Encoding UTF8 '{tmp}';"
        "$s.Speak($t);"
    )
    try:
        subprocess.Popen(["powershell", "-NoProfile", "-Command", ps],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"  [TTS 跳过] {e}")


# ============================================================
#  语音：麦克风 / 模拟
# ============================================================
def load_asr(path: Path, threads=4):
    from pywhispercpp.model import Model
    print(f"  加载语音模型 {path.name} ...")
    t0 = time.time()
    m = Model(str(path), n_threads=threads, print_progress=False, print_realtime=False)
    print(f"  完成（{time.time() - t0:.1f}s）")
    return m


def listen(blocks, src_sr, thr_arg=0.0):
    """把音频流切成一句一句，逐句 yield 16k 音频。"""
    import speech_demo as sd

    BLK, SR = sd.BLK, sd.SR
    MIN_UTT, MAX_UTT, SIL_END = 0.5, 12.0, 0.75
    buf = np.zeros(0, np.float32)
    speaking, silence = False, 0.0
    thr = thr_arg if thr_arg > 0 else 0.01
    noise, calib, hits, preroll = None, [], 0, []
    sum_sq, nsamp = 0.0, 0

    def loud():
        return nsamp > 0 and (sum_sq / nsamp) ** 0.5 >= thr * 0.6

    for blk in blocks:
        x = blk if src_sr == SR else sd._resample(blk, src_sr, SR)
        rms = float(np.sqrt(float(np.mean(x * x)) + 1e-12))
        preroll.append(x)
        if len(preroll) > 3:
            preroll.pop(0)

        if noise is None and thr_arg <= 0:
            calib.append(rms)
            if len(calib) < 20:
                continue
            noise = float(np.median(calib))
            thr = max(noise * 4.0, 0.010)
            print(f"  环境噪声 {noise:.4f} → 说话阈值 {thr:.4f}")
            continue

        if rms > thr:
            silence = 0.0
            hits += 1
            if not speaking and hits >= 3:
                speaking = True
                buf = np.concatenate(preroll) if preroll else np.zeros(0, np.float32)
                sum_sq, nsamp = float(np.sum(buf * buf)), len(buf)
            elif speaking:
                buf = np.append(buf, x)
                sum_sq += float(np.sum(x * x)); nsamp += len(x)
        elif speaking:
            hits = 0
            silence += BLK
            buf = np.append(buf, x)
            sum_sq += float(np.sum(x * x)); nsamp += len(x)
        else:
            hits = 0

        dur = len(buf) / SR
        if speaking and (silence >= SIL_END or dur >= MAX_UTT):
            if dur >= MIN_UTT and loud():
                yield buf[-int(MAX_UTT * SR):]
            speaking, buf = False, np.zeros(0, np.float32)
            sum_sq, nsamp = 0.0, 0

    # 音频流结束时若还在说话（模拟模式读完 / 麦克风被关闭），把最后一句收掉
    if speaking and len(buf) / SR >= MIN_UTT and loud():
        yield buf


def open_mic(device=None):
    import sounddevice as sd

    dev = int(device) if (device is not None and str(device).isdigit()) else device
    info = (sd.query_devices(dev, "input") if dev is not None
            else sd.query_devices(kind="input"))
    print(f"  麦克风：{info['name']}")
    src_sr = 16000
    try:
        probe = sd.InputStream(device=dev, channels=1, samplerate=src_sr, dtype="float32")
        probe.close()
    except Exception:
        src_sr = int(info["default_samplerate"])
        print(f"  该设备不支持 16 kHz，按 {src_sr} Hz 采集后重采样")
    return dev, src_sr


def run_voice(args, chunks, vecs):
    import speech_demo as sd

    asr = load_asr(MODELS / args.asr_model, args.threads)
    asr_args = SimpleNamespace(lang="zh", prompt=args.asr_prompt or build_asr_prompt(chunks))
    if args.asr_prompt:
        print(f"  识别词表（手动）：{args.asr_prompt[:70]}…")
    else:
        print("  识别词表（自动取自知识库）已启用")
    pcm = MODELS / "_vrag_tmp.wav"
    round_no = 0
    last_answer = ""      # 用它识别"自己的回声"：喇叭播报被麦克风收回去

    try:
        if args.simulate:
            src = Path(args.simulate)
            if not src.exists():
                print(f"[X] 找不到 {src}")
                return 1
            print(f"  模拟输入：{src.name}")
            blocks = sd._file_blocks(src, args.fast)
            src_sr = 16000
        else:
            dev, src_sr = open_mic(args.device)
            blocks = sd._mic_blocks(dev, src_sr)

        print("\n  开始收音。说完一句停顿一下，它就会回答。Ctrl+C 结束。\n")
        for audio in listen(blocks, src_sr, args.thr):
            round_no += 1
            t0 = time.time()
            question = sd._decode_utt(asr, audio, asr_args, pcm)
            t_asr = time.time() - t0
            if not question:
                continue

            # 回声检测：新问题跟上一轮的回答高度重合 → 那是它自己在说话，跳过
            qb = _bigrams(question)
            if last_answer and qb and len(qb & _bigrams(last_answer)) / len(qb) > 0.5:
                continue

            print(f"{'─' * 62}")
            print(f"  〔你问〕{question}   （识别 {t_asr:.1f}s）")
            ans, hits, ev = answer(question, chunks, vecs, args.topk, args.llm,
                                   args.min_score, args.think)
            print(f"\n  〔回答〕{ans}\n")
            if is_no_info(ans):
                pass
            elif ev:
                print(f"  〔依据〕{tidy(ev)[:90]}\n")
            elif hits:
                sc, c = hits[0]
                print(f"  〔依据〕{c['source']}#{c['idx']}  相似度 {sc:.2f}")
                print(f"         {c['text'].replace(chr(10), ' ')[:90]}…\n")
            if args.speak:
                speak(ans)
                last_answer = ans
                time.sleep(min(6.0, max(1.2, len(ans) / 6.0)))   # 等它说完，别急着再听
            if args.simulate and round_no >= 1:
                break
    except KeyboardInterrupt:
        print("\n  已停止。")
    finally:
        pcm.unlink(missing_ok=True)
    return 0


# ============================================================
def main() -> int:
    ap = argparse.ArgumentParser(description="本地语音知识问答（离线）")
    ap.add_argument("--ingest", default=None, help="建索引：文件或目录")
    ap.add_argument("--ask", default=None, help="文字提问")
    ap.add_argument("--mic", action="store_true", help="麦克风语音提问")
    ap.add_argument("--simulate", default=None, help="用音频文件模拟提问")
    ap.add_argument("--speak", action="store_true", help="语音播报回答")
    ap.add_argument("--think", action="store_true", help="允许模型先思考（更慢）")
    ap.add_argument("--topk", type=int, default=3)
    ap.add_argument("--min-score", type=float, default=0.38)
    ap.add_argument("--llm", default="qwen3:0.6b")
    ap.add_argument("--asr-model", default="ggml-base.bin")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--device", default=None, help="麦克风编号")
    ap.add_argument("--asr-prompt", default=None, help="识别提示词（默认由知识库标题自动生成）")
    ap.add_argument("--thr", type=float, default=0.0, help="VAD 阈值，0=自动")
    ap.add_argument("--fast", action="store_true", help="模拟模式不按实时速度")
    args = ap.parse_args()

    if args.ingest:
        return cmd_ingest(Path(args.ingest))

    chunks, vecs = load_index()
    if chunks is None:
        return 1

    if args.ask:
        ans, hits, ev = answer(args.ask, chunks, vecs, args.topk, args.llm,
                               args.min_score, args.think)
        print(f"\n  〔回答〕{ans}\n")
        if is_no_info(ans):
            pass
        elif ev:
            print(f"  〔依据〕{tidy(ev)[:90]}\n")
        elif hits:
            sc, c = hits[0]
            print(f"  〔依据〕{c['source']}#{c['idx']}  相似度 {sc:.2f}")
            print(f"         {c['text'].replace(chr(10), ' ')[:90]}…\n")
        if args.speak:
            speak(ans)
        return 0

    if args.mic or args.simulate:
        return run_voice(args, chunks, vecs)

    print("用法：")
    print("  python labs\\voice_rag.py --ingest rag\\docs        # 建索引")
    print("  python labs\\voice_rag.py --ask \"我们班周几上AI课\"   # 文字提问")
    print("  python labs\\voice_rag.py --mic                     # 语音提问")
    return 0


if __name__ == "__main__":
    sys.exit(main())
