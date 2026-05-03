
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

import socket, requests, threading
from flask import Flask, request
app = Flask(__name__)
HITS = set()
class _D(threading.Thread):
    def run(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.bind(("127.0.0.1", 5353))
        while True:
            data, _ = s.recvfrom(2048)
            try:
                # crude name parser: pull labels
                i = 12; parts=[]
                while data[i] != 0:
                    n = data[i]; i+=1; parts.append(data[i:i+n].decode()); i+=n
                HITS.add(".".join(parts))
            except Exception: pass
_D(daemon=True).start()

@app.route("/preview")
def fetch():
    u = request.args.get("url","");
    try: requests.get(u, timeout=3); return "ok"
    except Exception: return "err", 502

@app.route("/dns/hits")
def hits():
    if "callback.acme.lab" in str(HITS):
        return open("/flag.txt").read().strip()
    return "no hits", 425

@app.route("/")
def home(): return ("Blind SSRF. Trigger DNS lookup to *.callback.acme.lab — "
                    "the in-container nameserver records hits. Then check /dns/hits.")
@app.route("/healthz")
def hz(): return "ok"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
