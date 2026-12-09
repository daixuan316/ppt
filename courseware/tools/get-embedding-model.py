"""从 ModelScope 下载 bge-small-zh-v1.5（只取 sentence-transformers 需要的那几个文件）"""
import json
import urllib.request
from pathlib import Path

NS, NAME = "BAAI", "bge-small-zh-v1.5"
BASE = f"https://modelscope.cn/models/{NS}/{NAME}/resolve/master/"
API = f"https://modelscope.cn/api/v1/models/{NS}/{NAME}/repo/files?Revision=master&Root="
OUT = Path(__file__).resolve().parent.parent / "models" / "bge-small-zh-v1.5"
SKIP = {"pytorch_model.bin", "configuration.json", ".gitattributes", "README.md", "figures"}

OUT.mkdir(parents=True, exist_ok=True)

with urllib.request.urlopen(API, timeout=30) as r:
    files = json.load(r)["Data"]["Files"]

todo = []
for f in files:
    name = f["Name"]
    if name in SKIP or name.endswith(".md"):
        continue
    todo.append((name, f["Size"]))

print(f"共 {len(todo)} 个文件，{sum(s for _, s in todo)/1e6:.1f} MB")
for name, size in todo:
    dst = OUT / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_size == size:
        print(f"  跳过 {name}（已存在）")
        continue
    url = BASE + name
    try:
        urllib.request.urlretrieve(url, dst)
        got = dst.stat().st_size
        flag = "OK " if got == size else "!! "
        print(f"  {flag}{name}  {got/1024:.0f} KB")
    except Exception as e:
        print(f"  XX {name}: {e}")

print("完成 →", OUT)
