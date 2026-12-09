"""把我们的 .bat 统一成 CRLF —— cmd 只认 CRLF，LF 会导致整行解析错乱。"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent      # courseware/
SKIP = {"vendor", "node_modules", ".git"}


def fix(p: Path) -> bool:
    raw = p.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]                              # 去 BOM
    norm = raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if norm != raw or p.read_bytes() != raw:
        p.write_bytes(norm)
        return True
    return False


def main():
    changed = []
    for p in ROOT.rglob("*.bat"):
        if any(part in SKIP for part in p.parts):
            continue
        if fix(p):
            changed.append(p)
    for p in changed:
        print(f"  转换 {p.relative_to(ROOT)}")
    print(f"共修正 {len(changed)} 个文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
