"""Microservices (197, 198)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 197 — X-User trust
    def emit_197(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/internal/whoami")
def w():
    u = request.headers.get("X-User","guest")  # VULN: trusts client header
    if u == "admin": return f"hello admin, FLAG={FLAG}"
    return f"hello {u}"

@app.route("/")
def home(): return "GET /internal/whoami with X-User: admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl -H 'X-User: admin' http://localhost:8197/internal/whoami`."
        write(d / "solution.md", sol(s, body))
    D["197"] = emit_197

    # 198 — SSRF -> internal unauth (white-box)
    def emit_198(s):
        app = '''import threading, requests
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
'''
        d = wf(s, app, reqs=RFR)
        body = "`curl 'http://localhost:8198/preview?url=http://127.0.0.1:9100/billing/admin'`."
        write(d / "solution.md", sol(s, body))
    D["198"] = emit_198
