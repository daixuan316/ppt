"""
班级 AI 助教 · 一键安装

做四件事：
    1. 检查 Python 版本，从 wheels/ 离线装依赖（不联网）
    2. 检查 Ollama，并把本地 GGUF 导入成 qwen3:0.6b
    3. 建知识库索引
    4. 自检 + 建桌面快捷方式

双击 安装.bat 即可，不用命令行。
"""
import base64
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"
WHEELS = ROOT / "wheels"
LABS = ROOT / "labs"
RAG = ROOT / "rag"
MARK = ROOT / ".installed"

OK, BAD, WARN = "[OK]", "[X]", "[!]"
problems = []


def say(msg=""):
    print(msg, flush=True)


def head(msg):
    say()
    say("=" * 62)
    say(f"  {msg}")
    say("=" * 62)


def check_python():
    v = sys.version_info
    say(f"  Python {v.major}.{v.minor}.{v.micro}  ({sys.executable})")
    if v < (3, 9):
        say(f"  {BAD} 版本太低，需要 3.10 / 3.11 / 3.12")
        problems.append("Python 版本过低")
        return False
    if (v.major, v.minor) not in ((3, 10), (3, 11), (3, 12)):
        say(f"  {WARN} 这个版本没有随包附带离线依赖，将尝试联网安装")
        problems.append(f"Python {v.major}.{v.minor} 需要联网安装依赖")
    else:
        say(f"  {OK} 版本可用")
    return True


def install_deps():
    req = ROOT / "requirements.txt"
    base = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "-q"]

    # 先试离线
    cmd = base + ["--no-index", "--find-links", str(WHEELS), "-r", str(req)]
    say("  正在从 wheels/ 离线安装依赖 ...")
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 0:
        say(f"  {OK} 离线依赖安装完成")
        return True

    say(f"  {WARN} 离线安装失败（多半是 Python 版本不匹配），尝试联网 ...")
    cmd = base + ["-r", str(req)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 0:
        say(f"  {OK} 联网安装完成")
        return True

    say(f"  {BAD} 依赖安装失败：")
    say((r.stderr or r.stdout or "")[-800:])
    problems.append("Python 依赖没装上")
    return False


def verify_imports():
    mods = ["numpy", "soundfile", "sounddevice", "pywhispercpp", "onnxruntime", "tokenizers"]
    bad = []
    for m in mods:
        r = subprocess.run([sys.executable, "-c", f"import {m}"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            bad.append(m)
    if bad:
        say(f"  {BAD} 缺少模块：{', '.join(bad)}")
        problems.append("模块缺失：" + ", ".join(bad))
        return False
    say(f"  {OK} 依赖模块齐全（不需要 torch）")
    return True


def find_ollama():
    exe = shutil.which("ollama")
    if exe:
        return exe
    for p in (Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Ollama" / "ollama.exe",
              Path(os.environ.get("ProgramFiles", "")) / "Ollama" / "ollama.exe"):
        if p.exists():
            return str(p)
    return None


def ensure_ollama():
    exe = find_ollama()
    if exe:
        say(f"  {OK} 已安装：{exe}")
        return exe

    setup = ROOT / "installers" / "OllamaSetup.exe"
    say(f"  {WARN} 没有找到 Ollama")
    if setup.exists():
        say(f"  发现安装包，正在安装（约 1-2 分钟，请在弹出的窗口点“安装”）...")
        try:
            subprocess.run([str(setup)], check=False)
        except Exception as e:
            say(f"  {BAD} 安装包启动失败：{e}")
        exe = find_ollama()
        if exe:
            say(f"  {OK} 安装完成：{exe}")
            return exe

    say(f"  {BAD} 需要先安装 Ollama（免费）：")
    say("       1) 打开 https://ollama.com/download  下载 Windows 版")
    say("       2) 装完重新双击 安装.bat")
    say("       或者把 OllamaSetup.exe 放到 installers\\ 目录，让本脚本自动安装")
    problems.append("缺 Ollama")
    return None


def ensure_server(exe):
    import urllib.request
    for _ in range(8):
        try:
            urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=2)
            say(f"  {OK} Ollama 服务已就绪")
            return True
        except Exception:
            pass
        time.sleep(1)
    say("  正在启动 Ollama 服务 ...")
    try:
        subprocess.Popen([exe, "serve"], creationflags=0x08000000)   # 隐藏窗口
    except Exception:
        pass
    for _ in range(20):
        time.sleep(1)
        try:
            urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=2)
            say(f"  {OK} Ollama 服务已就绪")
            return True
        except Exception:
            pass
    say(f"  {BAD} Ollama 服务没起来，请手动打开 Ollama 桌面程序后重试")
    problems.append("Ollama 服务没启动")
    return False


def ensure_model(exe):
    import urllib.request
    gguf = MODELS / "Qwen3-0.6B-Q8_0.gguf"
    if not gguf.exists():
        say(f"  {BAD} 缺少模型文件 models\\{gguf.name}")
        problems.append("缺大模型文件")
        return False

    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=5) as r:
            names = [m["name"] for m in json.load(r).get("models", [])]
    except Exception:
        names = []
    if any(n.split(":")[0] == "qwen3" for n in names):
        say(f"  {OK} 模型已在本机（{', '.join(names)}）")
        return True

    say("  正在把本地 GGUF 导入 Ollama（约 10 秒）...")
    r = subprocess.run([exe, "create", "qwen3:0.6b", "-f", "Modelfile.qwen3-0.6b"],
                       cwd=str(MODELS), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        say(f"  {BAD} 导入失败：{(r.stderr or r.stdout)[-400:]}")
        problems.append("模型导入失败")
        return False
    say(f"  {OK} 模型导入完成")
    return True


def ensure_index():
    idx = RAG / "index.json"
    if idx.exists():
        say(f"  {OK} 知识库索引已存在")
        return True
    say("  正在建知识库索引 ...")
    r = subprocess.run([sys.executable, str(LABS / "voice_rag.py"), "--ingest", str(RAG / "docs")],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 0 and idx.exists():
        say(f"  {OK} 索引已建好")
        return True
    say(f"  {BAD} 建索引失败：{(r.stderr or r.stdout)[-400:]}")
    problems.append("知识库索引没建好")
    return False


def self_test():
    say("  正在做一次真实问答（约 5 秒）...")
    r = subprocess.run([sys.executable, str(LABS / "voice_rag.py"), "--ask", "我们班星期几上人工智能课？"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    if r.returncode == 0 and "回答" in out:
        for line in out.splitlines():
            if "回答" in line or "依据" in line:
                say("    " + line.strip())
        say(f"  {OK} 自检通过")
        return True
    say(f"  {BAD} 自检失败：{out[-500:]}")
    problems.append("自检没通过")
    return False


def desktop_dir():
    """真实桌面路径 —— 很多电脑被 OneDrive 重定向，USERPROFILE\\Desktop 并不存在。"""
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders")
        val, _ = winreg.QueryValueEx(key, "Desktop")
        p = Path(os.path.expandvars(val))
        if p.exists():
            return p
    except Exception:
        pass
    for cand in (Path(os.environ.get("USERPROFILE", "")) / "Desktop",
                 Path(os.environ.get("OneDrive", "")) / "Desktop"):
        if str(cand) and cand.exists():
            return cand
    return None


def make_shortcut():
    bat = ROOT / "启动.bat"
    if not bat.exists():
        return False
    desktop = desktop_dir()
    if desktop is None:
        return False
    lnk = desktop / "班级AI助教.lnk"
    # 用 -EncodedCommand 传中文路径，避免 PowerShell 编码问题
    ps = (
        f"$ws=New-Object -ComObject WScript.Shell;"
        f"$s=$ws.CreateShortcut('{lnk}');"
        f"$s.TargetPath='{bat}';"
        f"$s.WorkingDirectory='{ROOT}';"
        f"$s.IconLocation='%SystemRoot%\\System32\\shell32.dll,14';"
        f"$s.Description='班级 AI 助教 · 语音问答';"
        f"$s.Save()"
    )
    enc = base64.b64encode(ps.encode("utf-16-le")).decode()
    r = subprocess.run(["powershell", "-NoProfile", "-EncodedCommand", enc],
                       capture_output=True, text=True)
    return r.returncode == 0 and lnk.exists()


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    say()
    say("  班级 AI 助教 · 一键安装")
    say("  ─────────────────────────────────────────────")
    say(f"  安装位置：{ROOT}")

    head("第 1 步 / 4　检查 Python")
    check_python()

    head("第 2 步 / 4　安装依赖（离线）")
    if install_deps():
        verify_imports()

    head("第 3 步 / 4　准备 Ollama 与模型")
    exe = ensure_ollama()
    if exe and ensure_server(exe):
        ensure_model(exe)

    head("第 4 步 / 4　建索引 + 自检")
    ensure_index()
    if not problems:
        self_test()

    # ---- 收尾 ----
    head("安装结果")
    if make_shortcut():
        say(f"  {OK} 桌面已创建快捷方式「班级AI助教」")
    else:
        say(f"  {WARN} 没建成桌面快捷方式，直接双击目录里的 启动.bat 也一样")

    if problems:
        say()
        say(f"  {BAD} 还有 {len(problems)} 项没完成：")
        for p in problems:
            say(f"     - {p}")
        say()
        say("  处理完后重新双击 安装.bat；还是不行就双击 诊断.bat 把报告发给老师。")
        say()
        return 1

    MARK.write_text(json.dumps({"at": time.strftime("%Y-%m-%d %H:%M:%S"),
                                "python": sys.version.split()[0]}, ensure_ascii=False),
                    encoding="utf-8")
    # 记住安装时用的解释器，启动脚本就用它（避免 PATH 里是另一个没装依赖的 python）
    (ROOT / "run-python.bat").write_text(
        f'@echo off\r\n"{sys.executable}" %*\r\n', encoding="ascii", errors="replace")
    say()
    say(f"  {OK} 全部完成！")
    say()
    say("  用法：双击桌面的「班级AI助教」，浏览器会自动打开。")
    say("        点麦克风说一句话，或者直接打字提问。")
    say()
    return 0


if __name__ == "__main__":
    code = main()
    try:
        input("  按回车键关闭 ...")
    except Exception:
        pass
    sys.exit(code)
