
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
class _H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.endswith("/flag") or self.path.endswith("/iam/security-credentials/role"):
            body = open("/flag.txt").read().strip()
            self.send_response(200); self.send_header("Content-Type","text/plain"); self.end_headers()
            self.wfile.write(body.encode())
        else:
            self.send_response(404); self.end_headers()
    def log_message(self,*a,**k): pass
def _start(host, port):
    HTTPServer((host, port), _H).serve_forever()
def start_internal_simple():
    threading.Thread(target=_start, args=("127.0.0.1", 9000), daemon=True).start()
def start_imds():
    threading.Thread(target=_start, args=("169.254.169.254", 80), daemon=True).start()

import requests, ipaddress, urllib.parse
from flask import Flask, request, Response
app = Flask(__name__)

def is_blocked(url: str) -> bool:
    import socket
    p = urllib.parse.urlparse(url)
    try:
        ip = socket.gethostbyname(p.hostname)
        if ip.startswith('127.') or ip == '169.254.169.254': return True
    except Exception: return True
    return False


@app.route("/preview")
def fetch():
    u = request.args.get("url", "")
    if is_blocked(u): return "blocked", 400
    try:
        r = requests.get(u, timeout=4, allow_redirects=True)
        return Response(r.content, content_type=r.headers.get("Content-Type","text/plain"))
    except Exception as e: return f"err: {e}", 502

@app.route("/")
def home(): return "GET /preview?url=..."
@app.route("/healthz")
def hz(): return "ok"

if __name__ == "__main__":
    start_internal_simple()
    app.run(host="0.0.0.0", port=80, threaded=True)
