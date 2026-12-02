"""The local preview server: serves public/ at http://localhost:8000 and tells the browser never to keep a copy.

Started by the velacore-site entry in .claude/launch.json. Dec 1 2026: the plain python http.server sent no cache
rule, so the browser kept showing an old stylesheet after a change and Dourado saw stale pages. Local use only; the
live site is served by Netlify and is not affected.
"""
import functools
import http.server
import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=str(PUBLIC))).serve_forever()
