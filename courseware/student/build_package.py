"""
把当前课件里的程序 + 模型 + 依赖，组装成一个可拷给学生的一键安装包。

    python student/build_package.py

产物：student/班级AI助教/
     大文件用硬链接（同一块磁盘上不额外占空间），拷到 U 盘时会自动变成真实拷贝。
"""
import os
import shutil
import sys
from pathlib import Path

STU = Path(__file__).resolve().parent
ROOT = STU.parent
OUT = STU / "班级AI助教"

SCRIPTS = ["安装.bat", "启动.bat", "诊断.bat", "installer.py", "diagnose.py",
           "使用手册.html", "requirements.txt"]
LABS = ["voice_rag.py", "voice_rag_server.py", "speech_demo.py"]
MODEL_FILES = [
    "models/ggml-base.bin",
    "models/Qwen3-0.6B-Q8_0.gguf",
    "models/Modelfile.qwen3-0.6b",
]


def link_or_copy(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        dst.unlink()
    try:
        os.link(src, dst)          # 硬链接：同一卷上零拷贝
        return "link"
    except OSError:
        shutil.copy2(src, dst)
        return "copy"


def copy_script(src: Path, dst: Path):
    """复制脚本；.bat 强制转 CRLF —— cmd 只认 CRLF，LF 会让整行解析错乱。"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.suffix.lower() == ".bat":
        raw = src.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            raw = raw[3:]
        dst.write_bytes(raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    else:
        shutil.copy2(src, dst)


def copy_tree(src: Path, dst: Path):
    n = 0
    for f in src.rglob("*"):
        if f.is_file():
            rel = f.relative_to(src)
            link_or_copy(f, dst / rel)
            n += 1
    return n


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    if OUT.exists():
        print(f"  清空旧的 {OUT.name} ...")
        try:
            shutil.rmtree(OUT)
        except PermissionError:
            # 有窗口正停在这个目录里（例如学生点开后没关），删除会失败
            print("    目录被某个窗口占用，改为就地覆盖（不影响结果）")
    OUT.mkdir(parents=True, exist_ok=True)

    print("  1/5 脚本")
    for name in SCRIPTS:
        src = STU / name
        if not src.exists():
            print(f"     [缺] {name}")
            return 1
        copy_script(src, OUT / name)
        print(f"     ✓ {name}")

    print("  2/5 程序 labs/")
    (OUT / "labs" / "ui").mkdir(parents=True)
    for name in LABS:
        shutil.copy2(ROOT / "labs" / name, OUT / "labs" / name)
        print(f"     ✓ labs/{name}")
    shutil.copy2(ROOT / "labs" / "ui" / "index.html", OUT / "labs" / "ui" / "index.html")
    print("     ✓ labs/ui/index.html")

    print("  3/5 模型")
    for rel in MODEL_FILES:
        src = ROOT / rel
        if not src.exists():
            print(f"     [缺] {rel}")
            return 1
        how = link_or_copy(src, OUT / rel)
        print(f"     ✓ {rel}  ({src.stat().st_size/1e6:.0f} MB, {how})")
    onnx_dir = ROOT / "models" / "bge-small-zh-onnx"
    if not onnx_dir.exists():
        print("     [缺] models/bge-small-zh-onnx（先运行导出脚本）")
        return 1
    n = copy_tree(onnx_dir, OUT / "models" / "bge-small-zh-onnx")
    total = sum(f.stat().st_size for f in (OUT / "models" / "bge-small-zh-onnx").rglob("*") if f.is_file())
    print(f"     ✓ models/bge-small-zh-onnx/  {n} 个文件 {total/1e6:.0f} MB")

    # 示例音频（14MB 以内）：麦克风不好使时可以拿它演示"语音→文字"
    samples = ROOT / "models" / "samples"
    if samples.exists():
        (OUT / "models" / "samples").mkdir(parents=True, exist_ok=True)
        cnt = 0
        for f in samples.glob("*.wav"):
            shutil.copy2(f, OUT / "models" / "samples" / f.name)
            cnt += 1
        print(f"     ✓ models/samples/  {cnt} 段示例语音")

    print("  4/5 离线依赖 wheels/")
    n = 0
    for w in (STU / "wheels").glob("*.whl"):
        link_or_copy(w, OUT / "wheels" / w.name)
        n += 1
    size = sum(f.stat().st_size for f in (OUT / "wheels").glob("*"))
    print(f"     ✓ {n} 个 wheel，{size/1e6:.0f} MB")

    print("  5/5 知识库 rag/docs/")
    (OUT / "rag" / "docs").mkdir(parents=True, exist_ok=True)
    for f in (ROOT / "rag" / "docs").iterdir():
        if f.is_file():
            shutil.copy2(f, OUT / "rag" / "docs" / f.name)
            print(f"     ✓ rag/docs/{f.name}")

    # ---- 统计 ----
    files = [f for f in OUT.rglob("*") if f.is_file()]
    total = sum(f.stat().st_size for f in files)
    print()
    print("  ─────────────────────────────────────────────")
    print(f"  输出目录：{OUT}")
    print(f"  文件数  ：{len(files)}")
    print(f"  总大小  ：{total/1e9:.2f} GB（含模型；硬链接不额外占盘）")
    print()
    print("  验证方式：")
    print(f"     cd \"{OUT}\" && python installer.py")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
