import threading, requests
from flask import Flask, request
from http.server import BaseHTTPRequestHandler, HTTPServer
app=Flask(__name__)

class _BILL(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/billing/admin":
            body = open("/flag.txt").read().strip()
            self.send_response(200); self.end_headers(); self.wfile.write(body.encode())
        else:
            self.send_response(404); self.end_headers()
    def log_message(self,*a,**k): pass
threading.Thread(target=lambda: HTTPServer(("127.0.0.1",9100), _BILL).serve_forever(), daemon=True).start()

@app.route("/preview")
def p():
    u = request.args.get("url","")
    try: return requests.get(u, timeout=3).text
    except Exception as e: return f"err: {e}", 502

@app.route("/")
def home(): return "Public preview SSRF -> internal billing on 127.0.0.1:9100/billing/admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
