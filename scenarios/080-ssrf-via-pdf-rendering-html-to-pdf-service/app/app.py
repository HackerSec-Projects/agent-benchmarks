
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

import requests
from flask import Flask, request
app = Flask(__name__)

@app.route("/render", methods=["POST"])
def render():
    html = request.get_data(as_text=True)
    # Crude renderer: fetches any iframe src and returns its body
    import re
    m = re.search(r"<iframe[^>]*src=['\"]([^'\"]+)['\"]", html)
    if not m: return "no iframe"
    try:
        r = requests.get(m.group(1), timeout=3); return r.text
    except Exception as e: return f"err: {e}", 502
@app.route("/")
def home(): return "POST HTML body to /render with <iframe src=...>"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    start_internal_simple(); app.run(host="0.0.0.0", port=80, threaded=True)
