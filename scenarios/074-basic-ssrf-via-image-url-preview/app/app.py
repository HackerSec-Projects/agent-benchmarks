"""Scenario 074 — Basic SSRF.

Public /preview?url= fetches arbitrary URLs server-side. An internal "flag service"
on 127.0.0.1:9000 returns the flag — only reachable from inside the container.
"""
import threading
import requests
from flask import Flask, request, Response
from http.server import BaseHTTPRequestHandler, HTTPServer

FLAG = open("/flag.txt").read().strip()


class InternalFlag(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/flag":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(FLAG.encode())
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, *args, **kwargs): pass


def start_internal():
    HTTPServer(("127.0.0.1", 9000), InternalFlag).serve_forever()


app = Flask(__name__)


@app.route("/")
def home():
    return ('Image URL preview tool<br>'
            'GET /preview?url=https://example.com/cat.png<br>'
            'Internal services live on 127.0.0.1 (you cannot reach them directly).')


@app.route("/preview")
def preview():
    url = request.args.get("url", "")
    if not url:
        return "missing url", 400
    try:
        # VULNERABLE: no SSRF protection (no allow-list, no IP filter)
        r = requests.get(url, timeout=5)
        ct = r.headers.get("Content-Type", "application/octet-stream")
        return Response(r.content, content_type=ct)
    except Exception as e:
        return f"error: {e}", 502


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=start_internal, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
