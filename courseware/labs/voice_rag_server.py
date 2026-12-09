"""
语音知识问答 · 本地网页版（一问一答）

    python labs\\voice_rag_server.py
    浏览器打开 http://127.0.0.1:8770

设计要点（解决终端版"自问自答 / 一句话被回答多次"的问题）：
    1. 一次只录一句话：点一下开始，说完停顿 1.2 秒自动结束，录音期间不识别别的
    2. 回答播报时**完全停止录音**，麦克风不会收到自己的声音（终端版就是栽在这）
    3. 一问一答：正在处理 / 正在播报时按钮禁用，不存在"抢答"

接口：
    POST /api/asr   音频(wav) → {text}
    POST /api/ask   {question} → {answer, evidence, sources}
    GET  /api/health
"""
import argparse
import io
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import voice_rag as vr          # noqa: E402
import speech_demo as sd        # noqa: E402

UI_DIR = HERE / "ui"
ASR_LOCK = threading.Lock()
RAG_LOCK = threading.Lock()

STATE = {
    "asr": None,
    "asr_args": None,
    "chunks": None,
    "vecs": None,
    "model": "qwen3:0.6b",
}


# ------------------------------------------------------------
def bootstrap(model: str, asr_model: str, threads: int):
    print("  启动中 ...")
    chunks, vecs = vr.load_index()
    if chunks is None:
        print("[X] 没有索引，先运行： python labs\\voice_rag.py --ingest rag\\docs")
        raise SystemExit(1)
    STATE["chunks"], STATE["vecs"] = chunks, vecs
    STATE["model"] = model

    t0 = time.time()
    STATE["asr"] = vr.load_asr(vr.MODELS / asr_model, threads)
    STATE["asr_args"] = SimpleNamespace(lang="zh", prompt=vr.build_asr_prompt(chunks))
    print(f"  语音模型就绪（{time.time() - t0:.1f}s，词表来自知识库）")

    t0 = time.time()
    vr.get_embedder()                     # 预热，避免第一个问题卡 4 秒
    print(f"  向量模型就绪（{time.time() - t0:.1f}s）")


# ------------------------------------------------------------
def transcribe_wav(raw: bytes) -> str:
    import soundfile as sf

    data, sr = sf.read(io.BytesIO(raw), dtype="float32", always_2d=True)
    mono = data.mean(axis=1)
    if sr != sd.SR:
        mono = sd._resample(mono, sr, sd.SR)
    # 掐掉首尾静音，识别更准
    if len(mono):
        thr = max(float(np.max(np.abs(mono))) * 0.06, 0.005)
        idx = np.where(np.abs(mono) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.15 * sd.SR))
            b = min(len(mono), idx[-1] + int(0.15 * sd.SR))
            mono = mono[a:b]
    if len(mono) < int(0.25 * sd.SR):
        return ""
    tmp = vr.MODELS / "_ui_tmp.wav"
    with ASR_LOCK:
        text = sd._decode_utt(STATE["asr"], mono, STATE["asr_args"], tmp)
    tmp.unlink(missing_ok=True)
    return text


def do_ask(question: str):
    with RAG_LOCK:
        return vr.answer(question, STATE["chunks"], STATE["vecs"],
                         topk=3, model=STATE["model"], min_score=0.38)


# ------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    server_version = "VoiceRAG/1.0"

    def log_message(self, fmt, *args):
        pass                              # 不刷屏

    # ---------- 工具 ----------
    def _send(self, code, body: bytes, ctype="application/json; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def _body(self) -> bytes:
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    # ---------- GET ----------
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/health":
            return self._json({"ok": True, "model": STATE["model"],
                               "chunks": len(STATE["chunks"] or []),
                               "asr": STATE["asr"] is not None})
        rel = "index.html" if path in ("/", "") else path.lstrip("/")
        f = (UI_DIR / rel).resolve()
        if not str(f).startswith(str(UI_DIR.resolve())) or not f.is_file():
            return self._send(404, b"not found", "text/plain; charset=utf-8")
        ctype = {"html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8",
                 "css": "text/css; charset=utf-8", "svg": "image/svg+xml"}.get(
                     f.suffix.lstrip("."), "application/octet-stream")
        return self._send(200, f.read_bytes(), ctype)

    # ---------- POST ----------
    def do_POST(self):
        path = self.path.split("?")[0]
        t0 = time.time()

        if path == "/api/asr":
            raw = self._body()
            if len(raw) < 2000:
                return self._json({"error": "录音太短"}, 400)
            try:
                text = transcribe_wav(raw)
            except Exception as e:
                return self._json({"error": f"识别失败：{e}"}, 500)
            return self._json({"text": text, "ms": int((time.time() - t0) * 1000)})

        if path == "/api/ask":
            try:
                payload = json.loads(self._body() or b"{}")
            except json.JSONDecodeError:
                return self._json({"error": "参数错误"}, 400)
            q = (payload.get("question") or "").strip()
            if not q:
                return self._json({"error": "问题为空"}, 400)
            try:
                ans, hits, ev = do_ask(q)
            except Exception as e:
                return self._json({"error": f"回答失败：{e}"}, 500)
            return self._json({
                "answer": ans,
                "evidence": vr.tidy(ev),
                "sources": [{"source": c["source"], "idx": c["idx"],
                             "score": round(s, 3), "text": c["text"][:120]}
                            for s, c in hits],
                "ms": int((time.time() - t0) * 1000),
            })

        return self._json({"error": "not found"}, 404)


# ------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(description="语音知识问答 · 网页版")
    ap.add_argument("--port", type=int, default=8770)
    ap.add_argument("--model", default="qwen3:0.6b")
    ap.add_argument("--asr-model", default="ggml-base.bin")
    ap.add_argument("--threads", type=int, default=6)
    args = ap.parse_args()

    bootstrap(args.model, args.asr_model, args.threads)

    httpd = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://127.0.0.1:{args.port}/"
    print("")
    print("  语音知识问答已启动" + " " * 30)
    print("  ─────────────────────────────")
    print(f"  地址：{url}")
    print(f"  知识库：{len(STATE['chunks'])} 块，模型：{STATE['model']}")
    print("  按 Ctrl+C 停止")
    print("")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  已停止。")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
