"""
现场演示 2：语音转文字（完全离线，走本地 ggml 模型）

依赖：pip install pywhispercpp soundfile numpy
模型：models/ggml-base.bin（142MB，已随课件打包）

用法：
    python speech_demo.py                       # 用 models/samples 里的示例音频
    python speech_demo.py --audio 学生录音.wav    # 用自己的录音
    python speech_demo.py --audio a.mp3 --lang zh
    python speech_demo.py --model models/ggml-tiny.bin   # 换更小的模型（更快更差）

     python speech_demo.py --mic                 # ★ 麦克风实时转写（说完一句就出字）
     python speech_demo.py --mic --list-devices  # 看看有哪些麦克风
     python speech_demo.py --simulate models/samples/02-课表.wav  # 用文件模拟麦克风，彩排用

说明：
    1. whisper.cpp 需要 16kHz 单声道 wav。这里用 soundfile + numpy 自动转换，
       所以 mp3/m4a 只要 soundfile 能读就行（mp3 需要额外解码器，建议先转 wav）。
    2. 中文识别用 base 模型已经能用；老师录一段标准普通话，准确率很高。
    3. 现场还可以故意说方言 / 说人名，让学生看它错在哪 —— 错误比正确更有教学价值。
"""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if HERE.name == "labs" else HERE
MODELS = ROOT / "models"

# whisper 的中文输出有时是繁体，装了这个就自动转简体（可选依赖）
try:
    from opencc import OpenCC
    _cc = OpenCC("t2s")
    HAS_OPENCC = True
except Exception:
    _cc = None
    HAS_OPENCC = False


def to_simplified(text: str) -> str:
    return _cc.convert(text) if HAS_OPENCC else text


def to_wav16k(src: Path, dst: Path) -> Path:
    """把任意音频转成 16kHz 单声道 wav（whisper.cpp 的硬要求）。"""
    import numpy as np
    import soundfile as sf

    data, sr = sf.read(str(src), dtype="float32", always_2d=True)
    mono = data.mean(axis=1)  # 多声道取平均
    if sr != 16000:
        n = int(round(len(mono) * 16000 / sr))
        idx = np.linspace(0, len(mono) - 1, n)
        mono = np.interp(idx, np.arange(len(mono)), mono).astype("float32")
    # 归一化，避免录音音量过小
    peak = float(np.max(np.abs(mono))) or 1.0
    if peak > 0.99:
        mono = mono / peak * 0.95
    sf.write(str(dst), mono, 16000, subtype="PCM_16")
    return dst


# ============================================================
#  实时麦克风模式
#  策略：按句切分 + 局部一致性（LocalAgreement-2）
#        只有连续两次解码都一致的部分才"落定"，屏幕上的字不会往回跳
# ============================================================
SR = 16000               # whisper.cpp 硬要求
BLK = 0.03               # 每次取 30ms


def _cjk_width(s: str) -> int:
    """终端显示宽度：中文算 2，其它算 1。"""
    import unicodedata
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def _lcp(a: str, b: str) -> str:
    """最长公共前缀。"""
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return a[:n]


def _resample(x, src: int, dst: int):
    """带抗混叠的降采样（只依赖 numpy）。"""
    import numpy as np
    if src == dst:
        return x
    n = 101
    t = np.arange(n) - (n - 1) / 2
    fc = (0.45 * dst) / (src / 2)          # 归一化截止频率
    h = np.sinc(fc * t) * np.hamming(n)
    h = (h / h.sum()).astype(np.float32)
    y = np.convolve(x, h, mode="same").astype(np.float32)
    idx = np.linspace(0, len(y) - 1, max(1, int(round(len(y) * dst / src))))
    return np.interp(idx, np.arange(len(y)), y).astype(np.float32)


def _write_pcm16(path: Path, samples) -> None:
    import numpy as np
    import soundfile as sf
    sf.write(str(path), np.asarray(samples, dtype=np.float32), SR, subtype="PCM_16")


def _decode_utt(model, samples, args, pcm_path: Path) -> str:
    """把一段 16k 音频转成文字。"""
    _write_pcm16(pcm_path, samples)
    params = {"language": None if args.lang == "auto" else args.lang}
    if args.prompt and args.lang == "zh":
        params["initial_prompt"] = args.prompt
    segs = model.transcribe(str(pcm_path), **params)
    keep = []
    for s in segs:
        text = getattr(s, "text", str(s)).strip()
        if not _is_junk(text):
            keep.append(text)
    return "".join(keep).strip()


# whisper 在静音/噪声上会吐这些"幻觉"，必须挡掉，否则屏幕会莫名其妙出现一行字
JUNK_WORDS = ("字幕", "感谢观看", "请不吝点赞", "订阅", "打赏", "明镜与点点", "www.", "优优独播")


def _is_junk(text: str) -> bool:
    t = text.strip()
    if not t:
        return True
    if t.startswith("(") and t.endswith(")"):      # (字幕:xxx) 这类整句括号
        return True
    if any(k in t for k in JUNK_WORDS):
        return True
    if all(not ch.isalnum() for ch in t):          # 全是标点
        return True
    return False


def _realtime_loop(blocks, model, args, src_sr: int) -> int:
    """消费 16k 音频块，边收边出字。"""
    import numpy as np

    MIN_UTT = 0.6      # 太短不值得解码
    MAX_UTT = 12.0     # 单句上限，超了就强制断句
    HOP = 1.2          # 每积累这么久重解一次
    SIL_END = 0.75     # 静音这么久算一句说完
    CALIB = 20         # 0.6 秒静默校准环境噪声

    pcm = MODELS / "_mic_tmp.wav"
    buf = np.zeros(0, np.float32)
    speaking = False
    silence = 0.0
    last_decode = 0.0
    committed = ""     # 已"落定"的文字（只增不改）
    prev_hyp = ""
    noise = None
    thr = args.thr if args.thr > 0 else 0.01
    calib = []
    shown_w = 0
    n_utt = 0
    hits = 0                 # 连续超阈值帧数，防单帧尖峰误触发
    preroll = []             # 起句前保留 90ms，避免第一个字被切掉
    sum_sq = 0.0             # 整句能量，用于丢弃"其实没人说话"
    nsamp = 0
    t0 = time.time()

    def show(text: str, final: bool = False) -> None:
        nonlocal shown_w
        text = to_simplified(text)
        w = _cjk_width(text)
        pad = " " * max(0, shown_w - w)
        sys.stdout.write("\r" + text + pad + ("\n" if final else ""))
        sys.stdout.flush()
        shown_w = 0 if final else w

    def loud_enough() -> bool:
        return nsamp > 0 and (sum_sq / nsamp) ** 0.5 >= thr * 0.6

    try:
        for blk in blocks:
            x = blk if src_sr == SR else _resample(blk, src_sr, SR)
            rms = float(np.sqrt(float(np.mean(x * x)) + 1e-12))
            preroll.append(x)
            if len(preroll) > 3:
                preroll.pop(0)

            # ---- 校准 ----
            if noise is None and args.thr <= 0:
                calib.append(rms)
                if len(calib) < CALIB:
                    continue
                noise = float(np.median(calib))
                # 实测：TTS 语音块 RMS 中位数 ≈ 0.08，安静房间麦克风本底 ≈ 0.002
                # 取 max(4×本底, 0.010)：既压得住本底毛刺，又不至于听不到 1–2 米外的人声
                thr = max(noise * 4.0, 0.010)
                print(f"  环境噪声 {noise:.4f} → 说话阈值 {thr:.4f}")
                print("  太远说话听不清？用 --thr 0.006 手动压低阈值。")
                print("  现在开始说话。说完停顿一下就会定格成一行，Ctrl+C 结束。\n")
                continue
            elif noise is None:
                noise = thr
                print(f"  使用指定阈值 {thr:.4f}，开始收音。\n")

            # ---- 语音活动检测 ----
            if rms > thr:
                silence = 0.0
                hits += 1
                if not speaking and hits >= 3:          # 连续 3 帧才起句
                    speaking = True
                    n_utt += 1
                    buf = np.concatenate(preroll) if preroll else np.zeros(0, np.float32)
                    sum_sq = float(np.sum(buf * buf))
                    nsamp = len(buf)
                    committed = ""
                    prev_hyp = ""
                    last_decode = 0.0
                elif speaking:
                    buf = np.append(buf, x)
                    sum_sq += float(np.sum(x * x))
                    nsamp += len(x)
            elif speaking:
                hits = 0
                silence += BLK
                buf = np.append(buf, x)     # 尾巴也收，避免最后一个字被切掉
                sum_sq += float(np.sum(x * x))
                nsamp += len(x)
            else:
                hits = 0
                continue

            dur = len(buf) / SR
            head = f"[第 {n_utt} 句] "

            # ---- 边说边出：只把两次解码的公共前缀当已确定 ----
            if speaking and dur >= MIN_UTT and dur - last_decode >= HOP and loud_enough():
                hyp = _decode_utt(model, buf[-int(MAX_UTT * SR):], args, pcm)
                if prev_hyp:
                    common = _lcp(prev_hyp, hyp)
                    if len(common) > len(committed):
                        committed = common
                prev_hyp = hyp
                tail = hyp[len(committed):]
                if hyp:
                    show(head + (f"{committed}｜{tail}" if committed else hyp))
                last_decode = dur

            # ---- 一句结束 ----
            if speaking and (silence >= SIL_END or dur >= MAX_UTT):
                if loud_enough():
                    hyp = _decode_utt(model, buf[-int(MAX_UTT * SR):], args, pcm)
                    final = hyp or prev_hyp or committed
                    if final:
                        show(head + final, final=True)
                speaking = False
                buf = np.zeros(0, np.float32)
                committed = ""
                prev_hyp = ""
                last_decode = 0.0
                sum_sq = 0.0
                nsamp = 0

        # 音频流结束（模拟模式读完 / 麦克风被关闭）时，把最后一句收掉
        if speaking and len(buf) / SR >= MIN_UTT and loud_enough():
            hyp = _decode_utt(model, buf, args, pcm)
            final = hyp or prev_hyp or committed
            if final:
                show(f"[第 {n_utt} 句] {final}", final=True)

    except KeyboardInterrupt:
        print("\n  收到 Ctrl+C，收尾 ...")
        if speaking and len(buf) / SR >= MIN_UTT:
            hyp = _decode_utt(model, buf, args, pcm)
            if hyp:
                show(f"[第 {n_utt} 句] {hyp}", final=True)
    finally:
        pcm.unlink(missing_ok=True)

    print(f"\n  共识别 {n_utt} 句，用时 {time.time() - t0:.0f} 秒。")
    return 0


def _mic_blocks(device, samplerate: int):
    """把麦克风数据变成 30ms 一块的生成器。"""
    import queue
    import sounddevice as sd

    q = queue.Queue()

    def cb(indata, frames, time_info, status):
        q.put(indata[:, 0].copy())

    stream = sd.InputStream(
        device=device, channels=1, samplerate=samplerate,
        blocksize=int(samplerate * BLK), dtype="float32", callback=cb,
    )
    stream.start()
    print(f"  麦克风已打开：{samplerate} Hz")
    try:
        while True:
            yield q.get()
    finally:
        stream.stop()
        stream.close()


def _file_blocks(path: Path, fast: bool):
    """把一段音频当麦克风喂进来（彩排用，不插麦克风也能验）。"""
    import numpy as np
    import soundfile as sf

    data, sr = sf.read(str(path), dtype="float32", always_2d=True)
    mono = data.mean(axis=1)
    if sr != SR:
        mono = _resample(mono, sr, SR)
    # 前面补 0.8 秒静音，让噪声校准拿到真实本底
    mono = np.concatenate([np.zeros(int(SR * 0.8), np.float32), mono])
    step = int(SR * BLK)
    for i in range(0, len(mono), step):
        yield mono[i:i + step]
        if not fast:
            time.sleep(BLK)


def _load_model(model_path: Path, args):
    try:
        from pywhispercpp.model import Model
    except ImportError:
        print("[X] 缺少 pywhispercpp，请运行： pip install pywhispercpp")
        print("    离线安装： pip install --no-index --find-links _dl pywhispercpp")
        return None
    print(f"  加载模型 {model_path.name} ...")
    t0 = time.time()
    m = Model(str(model_path), n_threads=args.threads,
              print_progress=False, print_realtime=False)
    print(f"  完成（{time.time() - t0:.1f}s）")
    return m


def _run_realtime(model_path: Path, args) -> int:
    """--mic / --simulate 的入口。"""
    try:
        sys.stdout.reconfigure(line_buffering=True)   # 实时模式必须逐行输出
    except Exception:
        pass

    if args.simulate:
        p = Path(args.simulate)
        if not p.exists():
            print(f"[X] 找不到文件：{p}")
            return 1
        model = _load_model(model_path, args)
        if model is None:
            return 1
        print(f"  模拟模式：{p.name}（把这文件当成麦克风）\n")
        return _realtime_loop(_file_blocks(p, args.fast), model, args, SR)

    try:
        import sounddevice as sd
    except ImportError:
        print("[X] 缺少 sounddevice，请运行： pip install sounddevice")
        print("    （这台机器已装；机房新机才需要）")
        return 1

    dev = args.device
    if dev is not None and str(dev).isdigit():
        dev = int(dev)
    try:
        info = (sd.query_devices(dev, "input") if dev is not None
                else sd.query_devices(kind="input"))
    except Exception as e:
        print(f"[X] 找不到麦克风：{e}")
        print("    先运行 --list-devices 看看设备编号，再用 --device N 指定。")
        return 1

    print(f"  输入设备：{info['name']}")
    src_sr = SR
    try:
        probe = sd.InputStream(device=dev, channels=1, samplerate=SR, dtype="float32")
        probe.close()
    except Exception:
        src_sr = int(info["default_samplerate"])
        print(f"  该设备不支持 16 kHz，按 {src_sr} Hz 采集后重采样")

    model = _load_model(model_path, args)
    if model is None:
        return 1
    print()
    return _realtime_loop(_mic_blocks(dev, src_sr), model, args, src_sr)


def main() -> int:
    ap = argparse.ArgumentParser(description="离线语音转文字演示")
    ap.add_argument("--audio", default=None, help="音频文件；缺省用 models/samples 下第一个")
    ap.add_argument("--model", default=str(MODELS / "ggml-base.bin"), help="ggml 模型路径")
    ap.add_argument("--lang", default="zh", help="语言：zh / en / auto")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--prompt", default="以下是普通话的句子。",
                    help="初始提示，能让中文输出简体而不是繁体")
    ap.add_argument("--mic", action="store_true", help="麦克风实时转写")
    ap.add_argument("--simulate", default=None, help="用音频文件模拟麦克风（彩排用）")
    ap.add_argument("--list-devices", action="store_true", help="列出麦克风输入设备")
    ap.add_argument("--device", default=None, help="麦克风编号或名称片段")
    ap.add_argument("--thr", type=float, default=0.0, help="VAD 阈值，0 = 自动校准")
    ap.add_argument("--fast", action="store_true", help="模拟模式不按实时速度播放")
    args = ap.parse_args()

    # ---- 检查模型 ----
    model_path = Path(args.model)
    if not model_path.exists():
        print(f"[X] 找不到模型：{model_path}")
        print("    课件包里应自带 models/ggml-base.bin；也可以下载 ggml-tiny.bin（75MB）先用着。")
        return 1

    # ---- 设备列表 ----
    if args.list_devices:
        try:
            import sounddevice as sd
        except ImportError:
            print("[X] 缺少 sounddevice： pip install sounddevice")
            return 1
        print("可用的麦克风：")
        for i, d in enumerate(sd.query_devices()):
            if d["max_input_channels"] > 0:
                print(f"  [{i}] {d['name']}  ({int(d['default_samplerate'])} Hz, {d['max_input_channels']} ch)")
        print("\n用法： python speech_demo.py --mic --device 1")
        return 0

    # ---- 实时模式 ----
    if args.mic or args.simulate:
        return _run_realtime(model_path, args)

    # ---- 找音频 ----
    if args.audio:
        audio = Path(args.audio)
    else:
        cand = sorted((MODELS / "samples").glob("*.wav")) if (MODELS / "samples").exists() else []
        if not cand:
            print("[X] 没有指定音频，也没有内置示例。")
            print("    用法： python speech_demo.py --audio 你的录音.wav")
            return 1
        audio = cand[0]

    if not audio.exists():
        print(f"[X] 找不到音频：{audio}")
        return 1

    print(f"[1/3] 音频：{audio.name}")
    tmp = MODELS / "_tmp_16k.wav"
    try:
        to_wav16k(audio, tmp)
        print(f"      已转 16kHz 单声道（{tmp.stat().st_size / 1024:.0f} KB）")
    except Exception as e:
        print(f"[X] 音频读取失败：{e}")
        print("    提示：mp3 建议先用格式工厂/剪映导出成 wav。")
        return 1

    dur = tmp.stat().st_size / 32000  # 16kHz × 16bit = 32000 字节/秒

    # ---- 加载模型 ----
    try:
        from pywhispercpp.model import Model
    except ImportError:
        print("[X] 缺少 pywhispercpp，请运行： pip install pywhispercpp")
        print("    （课件包里 _dl/pywhispercpp-*.whl 可离线安装：")
        print("     pip install --no-index --find-links _dl pywhispercpp）")
        return 1

    print(f"[2/3] 加载模型：{model_path.name} ...")
    t0 = time.time()
    model = Model(
        str(model_path),
        n_threads=args.threads,
        print_progress=False,
        print_realtime=False,
    )
    print(f"      完成（{time.time() - t0:.1f}s）")

    # ---- 转写 ----
    print("[3/3] 开始识别 ...\n")
    t0 = time.time()
    lang = None if args.lang == "auto" else args.lang
    params = {"language": lang}
    if args.prompt and args.lang == "zh":
        params["initial_prompt"] = args.prompt
    segments = model.transcribe(str(tmp), **params)
    elapsed = time.time() - t0

    print("—— 识别结果 ——")
    texts = []
    for seg in segments:
        text = getattr(seg, "text", str(seg)).strip()
        if not text:
            continue
        if args.lang == "zh":
            text = to_simplified(text)
        texts.append(text)
        t_start = getattr(seg, "t0", None)
        t_end = getattr(seg, "t1", None)
        if t_start is not None and t_end is not None:
            # whisper.cpp 的时间单位是 10ms；超长片段会被钳到音频长度
            a, b = t_start / 100, min(t_end / 100, dur)
            print(f"  [{a:.1f}s → {b:.1f}s] {text}")
        else:
            print(f"  {text}")

    print("\n—— 全文 ——")
    joined = "".join(texts).replace(" ", "") if args.lang == "zh" else " ".join(texts)
    full = to_simplified(joined) if args.lang == "zh" else joined
    print("  " + full)
    print(f"\n用时 {elapsed:.1f}s，音频 {dur:.1f}s（{dur / elapsed:.1f}× 实时）")
    if args.lang == "zh" and not HAS_OPENCC:
        print("  提示：whisper 有时输出繁体。装上 opencc 可自动转简体：")
        print("        pip install opencc-python-reimplemented")

    tmp.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
