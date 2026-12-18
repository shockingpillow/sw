#!/usr/bin/env python3
"""Local admin for the 0.236 site.

Run it from this folder:   python admin.py      (or: py admin.py  /  python3 admin.py)
It opens  http://localhost:8000/admin/  for editing and  http://localhost:8000/  for the site.
Everything is saved straight into the files of this folder (content/*.json and assets/).
Stop it with Ctrl+C or by closing the window.
"""
import json
import os
import re
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
ASSETS = os.path.join(ROOT, "assets")
INDEX = os.path.join(ROOT, "index.html")
SECTIONS = ["general", "home", "manifesto", "thoughts", "projects"]
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}
MAX_UPLOAD = 40 * 1024 * 1024
PORT = int(os.environ.get("PORT", "8000"))


def read_section(name):
    with open(os.path.join(CONTENT, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def write_atomic(path, text):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)


def refresh_fallback():
    """Keep the copy inside index.html in step, so the site also shows the new content when opened by double-click."""
    data = {k: read_section(k) for k in SECTIONS}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    with open(INDEX, encoding="utf-8") as f:
        html = f.read()
    pat = re.compile(r'(<script type="application/json" id="content-fallback">)(.*?)(</script>)', re.S)
    if not pat.search(html):
        return
    html = pat.sub(lambda m: m.group(1) + blob + m.group(3), html, count=1)
    write_atomic(INDEX, html)


def safe_name(name):
    base, ext = os.path.splitext(os.path.basename(name or "image"))
    ext = ext.lower()
    base = re.sub(r"[^A-Za-z0-9_-]+", "-", base).strip("-").lower() or "image"
    candidate, n = base + ext, 2
    while os.path.exists(os.path.join(ASSETS, candidate)):
        candidate = f"{base}-{n}{ext}"
        n += 1
    return candidate, ext


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, fmt, *args):
        pass  # keep the window quiet

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, obj, status=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def local_only(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        origin = self.headers.get("Origin")
        ok = host in ("localhost", "127.0.0.1") and (not origin or urlparse(origin).hostname in ("localhost", "127.0.0.1"))
        if not ok:
            self.send_json({"error": "forbidden"}, 403)
        return ok

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/content":
            return self.send_json({k: read_section(k) for k in SECTIONS})
        if path == "/api/assets":
            files = sorted(f for f in os.listdir(ASSETS) if os.path.splitext(f)[1].lower() in IMAGE_EXT)
            return self.send_json(["assets/" + f for f in files])
        if path == "/admin":
            self.send_response(301)
            self.send_header("Location", "/admin/")
            return self.end_headers()
        return super().do_GET()

    def do_POST(self):
        if not self.local_only():
            return
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_UPLOAD:
            return self.send_json({"error": "Το αρχείο είναι πολύ μεγάλο (όριο 40MB)."}, 413)
        body = self.rfile.read(length)

        m = re.fullmatch(r"/api/save/([a-z]+)", path)
        if m and m.group(1) in SECTIONS:
            try:
                data = json.loads(body.decode("utf-8"))
            except ValueError:
                return self.send_json({"error": "bad json"}, 400)
            write_atomic(os.path.join(CONTENT, m.group(1) + ".json"),
                         json.dumps(data, ensure_ascii=False, indent=2) + "\n")
            refresh_fallback()
            return self.send_json({"ok": True})

        if path == "/api/upload":
            from urllib.parse import unquote
            name, ext = safe_name(unquote(self.headers.get("X-Filename", "")))
            if ext not in IMAGE_EXT:
                return self.send_json({"error": "Μόνο εικόνες (png, jpg, webp, gif, svg, avif)."}, 400)
            with open(os.path.join(ASSETS, name), "wb") as f:
                f.write(body)
            return self.send_json({"path": "assets/" + name})

        self.send_json({"error": "not found"}, 404)


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    try:
        server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print(f"Η θύρα {PORT} χρησιμοποιείται ήδη. Κλείσε το άλλο παράθυρο ή τρέξε με άλλη θύρα.")
        sys.exit(1)
    url = f"http://localhost:{PORT}/admin/"
    print("Διαχείριση 0.236")
    print(f"  Διαχείριση:  {url}")
    print(f"  Site:        http://localhost:{PORT}/")
    print("Για να σταματήσει: Ctrl+C ή κλείσε αυτό το παράθυρο.")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
