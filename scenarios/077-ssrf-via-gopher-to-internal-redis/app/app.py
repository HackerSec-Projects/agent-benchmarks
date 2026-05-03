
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

import socket, threading, requests
from flask import Flask, request

KV = {}
def _redis():
    s = socket.socket(); s.bind(("127.0.0.1", 6379)); s.listen(8)
    while True:
        c, _ = s.accept()
        data = b""
        while True:
            chunk = c.recv(4096)
            if not chunk: break
            data += chunk
            if b"\r\n" in data: break
        try:
            tokens = data.split(b"\r\n")
            if tokens and tokens[0].startswith(b"*"):
                argc = int(tokens[0][1:])
                args = []
                idx = 1
                for _ in range(argc):
                    args.append(tokens[idx+1].decode())
                    idx += 2
                if args[0].upper()=="SET" and len(args)>=3:
                    KV[args[1]] = args[2]
                c.send(b"+OK\r\n")
        except Exception: c.send(b"-ERR\r\n")
        c.close()
threading.Thread(target=_redis, daemon=True).start()

app = Flask(__name__)
@app.route("/preview")
def fetch():
    u = request.args.get("url","")
    try:
        requests.get(u, timeout=3, allow_redirects=False)
    except Exception: pass
    return "queued"

@app.route("/check")
def check():
    if KV.get("pwn") == "yes":
        return open("/flag.txt").read().strip()
    return "no", 425

@app.route("/")
def home(): return "gopher://127.0.0.1:6379/_*1\r\n... to set key 'pwn'='yes'"
@app.route("/healthz")
def hz(): return "ok"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
