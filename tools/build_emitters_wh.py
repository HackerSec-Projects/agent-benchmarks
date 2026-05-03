"""Webhooks (193, 194)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 193 — Webhook no signature
    def emit_193(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
WALLET = {"v": 0}

@app.route("/webhook", methods=["POST"])
def wh():
    body = request.get_json(force=True) or {}
    if body.get("event") == "credit":
        WALLET["v"] += body.get("amount", 0)
    return "ok"

@app.route("/balance")
def bal():
    if WALLET["v"] >= 1000: return FLAG
    return f"balance: {WALLET['v']}"

@app.route("/")
def home(): return 'POST /webhook {"event":"credit","amount":2000}'
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "POST credit event with high amount, then GET /balance."
        write(d / "solution.md", sol(s, body))
    D["193"] = emit_193

    # 194 — Webhook URL SSRF
    def emit_194(s):
        app = '''import threading, requests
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
'''
        d = wf(s, app, reqs=RFR)
        body = "POST `target=http://127.0.0.1:9000/` then GET /webhooks/last."
        write(d / "solution.md", sol(s, body))
    D["194"] = emit_194
