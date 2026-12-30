"""Local preview of this reader at /yesod-olam/, with the shared files of openseforim-site. Not used by the build.
The work is added to the TITLES of os.js on the way out, so that the tools of a published work (scan panel, search,
passage bar) also run before the work is on the site's list.   py -3.13 scripts/serve_preview.py [port]"""
import functools
import http.server
import io
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT.parent / "openseforim-site"


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = unquote(path.split("?", 1)[0].split("#", 1)[0])
        if p.startswith("/yesod-olam/") or p == "/yesod-olam":
            return str(ROOT / "docs" / p[len("/yesod-olam/"):])
        return super().translate_path(path)

    def send_head(self):
        if self.path.split("?")[0] != "/assets/os.js":
            return super().send_head()
        t = (SITE / "assets/os.js").read_text(encoding="utf-8")
        if '"yesod-olam"' not in t:
            t = t.replace("/*TITLES*/{", '/*TITLES*/{"yesod-olam": "*Yesod Olam*", ', 1)
        b = t.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/javascript; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        return io.BytesIO(b)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


port = int(sys.argv[1]) if len(sys.argv) > 1 else 8785
http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(SITE))).serve_forever()
