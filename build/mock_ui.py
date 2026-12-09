# -*- coding: utf-8 -*-
"""临时演示服务：把 labs/ui 的静态页面跑起来，并用固定数据回答 /api/*。
仅用于截图，不参与课程。"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

UI = Path(r"E:\project\ppt\courseware\labs\ui")

ANSWER = {
    "answer": "每周二下午第二节，在科创楼 302 机房。",
    "evidence": "本学期人工智能课安排在每周二下午第二节，地点是科创楼 302 机房。",
    "sources": [
        {"source": "班级课程手册.md", "idx": 1, "score": 0.681,
         "text": "【一、课程安排】本学期人工智能课安排在每周二下午第二节，地点是科创楼 302 机房。"},
        {"source": "班级课程手册.md", "idx": 5, "score": 0.412,
         "text": "【五、常用信息】机房管理员：李老师，办公室在科创楼 305。"},
        {"source": "班级课程手册.md", "idx": 3, "score": 0.365,
         "text": "【三、社团活动】人工智能社团的活动时间是每周五 16:30–18:00。"},
    ],
    "ms": 1180,
}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, body: bytes, ctype="application/json; charset=utf-8", code=200):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/api/health":
            return self._send(json.dumps({"ok": True, "model": "qwen3:0.6b", "chunks": 6, "asr": True}).encode())
        rel = "index.html" if path in ("/", "") else path.lstrip("/")
        f = (UI / rel).resolve()
        if not str(f).startswith(str(UI.resolve())) or not f.is_file():
            return self._send(b"not found", "text/plain; charset=utf-8", 404)
        ctype = {"html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8",
                 "css": "text/css; charset=utf-8", "svg": "image/svg+xml"}.get(f.suffix.lstrip("."),
                                                                              "application/octet-stream")
        return self._send(f.read_bytes(), ctype)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        self.rfile.read(n)
        if self.path.split("?")[0] == "/api/ask":
            return self._send(json.dumps(ANSWER, ensure_ascii=False).encode())
        return self._send(json.dumps({"text": "", "ms": 0}).encode())


if __name__ == "__main__":
    print("mock ui on http://127.0.0.1:8791")
    ThreadingHTTPServer(("127.0.0.1", 8791), H).serve_forever()
