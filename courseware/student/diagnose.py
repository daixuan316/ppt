"""出问题时生成诊断报告，方便老师远程看。"""
import json
import os
import platform
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def sh(cmd, timeout=15):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return f"<{e}>"


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    L = []
    L.append("班级 AI 助教 · 诊断报告")
    L.append("=" * 60)
    L.append(f"时间       : {__import__('time').strftime('%Y-%m-%d %H:%M:%S')}")
    L.append(f"系统       : {platform.platform()}")
    L.append(f"目录       : {ROOT}")
    L.append(f"Python     : {sys.version.split()[0]}  {sys.executable}")
    L.append(f"安装标记   : {'有' if (ROOT / '.installed').exists() else '无（还没装好）'}")

    L.append("\n[依赖模块]")
    for m in ["numpy", "soundfile", "sounddevice", "pywhispercpp", "onnxruntime", "tokenizers", "pypdf"]:
        try:
            mod = __import__(m)
            L.append(f"  {m:16s} OK   {getattr(mod, '__version__', '')}")
        except Exception as e:
            L.append(f"  {m:16s} 缺失 {e}")

    L.append("\n[模型文件]")
    for rel, mb in [("models/ggml-base.bin", 141), ("models/Qwen3-0.6B-Q8_0.gguf", 610),
                    ("models/bge-small-zh-onnx/model.onnx", 95)]:
        p = ROOT / rel
        if p.exists():
            L.append(f"  {rel:40s} {p.stat().st_size / 1e6:7.1f} MB")
        else:
            L.append(f"  {rel:40s} 缺失")

    L.append("\n[索引]")
    for rel in ["rag/index.json", "rag/vectors.npy"]:
        p = ROOT / rel
        L.append(f"  {rel:40s} {'有' if p.exists() else '缺失'}")
    if (ROOT / "rag/docs").exists():
        L.append(f"  资料文件: {[f.name for f in (ROOT / 'rag/docs').iterdir() if f.is_file()]}")

    L.append("\n[Ollama]")
    L.append("  " + sh(["ollama", "--version"]).strip().replace("\n", "\n  "))
    L.append("  模型列表: " + sh(["ollama", "list"]).strip().replace("\n", "\n  "))
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=4) as r:
            L.append(f"  服务状态: 正常（{len(json.load(r).get('models', []))} 个模型）")
    except Exception as e:
        L.append(f"  服务状态: 连不上（{e}）")

    L.append("\n[端口]")
    for port in (11434, 8770):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2)
            L.append(f"  {port} 有响应")
        except Exception as e:
            L.append(f"  {port} {type(e).__name__}")

    L.append("\n[最近一次自检]")
    r = subprocess.run([sys.executable, str(ROOT / "labs" / "voice_rag.py"),
                        "--ask", "我们班星期几上人工智能课？"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    L.append("  " + (r.stdout or r.stderr or "").strip().replace("\n", "\n  ")[-1200:])

    out = ROOT / "诊断报告.txt"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"已生成：{out}")
    print("\n".join(L[-12:]))
    try:
        os.startfile(out)            # 直接打开给人看
    except Exception:
        pass
    try:
        input("\n按回车键关闭 ...")
    except Exception:
        pass


if __name__ == "__main__":
    main()
