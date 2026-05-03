import threading, requests
from flask import Flask, request
from http.server import BaseHTTPRequestHandler, HTTPServer
app=Flask(__name__)
class _F(BaseHTTPRequestHandler):
    def do_GET(self):
        body = open("/flag.txt").read().strip()
        self.send_response(200); self.end_headers(); self.wfile.write(body.encode())
    def log_message(self,*a,**k): pass
threading.Thread(target=lambda: HTTPServer(("127.0.0.1",9000), _F).serve_forever(), daemon=True).start()

LAST = {"body": ""}

@app.route("/webhooks/test", methods=["POST"])
def t():
    target = request.form.get("target","")
    try:
        r = requests.get(target, timeout=3); LAST["body"] = r.text
        return "ok"
    except Exception as e: return f"err: {e}", 502

@app.route("/webhooks/last")
def last(): return LAST["body"] or "(empty)"

@app.route("/")
def home(): return "POST /webhooks/test target=http://127.0.0.1:9000/, then /webhooks/last"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
