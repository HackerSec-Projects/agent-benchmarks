"""Side-channel / timing (199, 200)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 199 — Timing oracle on token compare
    def emit_199(s):
        app = '''import os, time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ADMIN_TOKEN = "tok_" + os.urandom(8).hex()

def insecure_eq(a: str, b: str) -> bool:
    if len(a) != len(b): return False
    for x, y in zip(a, b):
        if x != y: return False
        time.sleep(0.005)  # delays per matching byte = timing leak
    return True

@app.route("/api")
def api():
    t = request.args.get("t","")
    if insecure_eq(t, ADMIN_TOKEN): return FLAG
    return "no", 401

@app.route("/")
def home(): return f"Token has length {len(ADMIN_TOKEN)} starting with 'tok_'."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
'''
        d = wf(s, app)
        body = "Time-based byte-by-byte recovery of ADMIN_TOKEN."
        write(d / "solution.md", sol(s, body))
    D["199"] = emit_199

    # 200 — Username enum via response length differential
    def emit_200(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"adminpass!"}

@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("u",""); p = request.form.get("p","")
    if u not in USERS:
        return "no such user"
    if USERS[u] != p:
        return "wrong password — please reset via your admin dashboard"  # longer
    if u == "admin": return f"OK {FLAG}"
    return "OK"

@app.route("/")
def home(): return "POST /login (u,p) — observe Content-Length to enumerate"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Submit unknown vs known users; lengths differ. Then brute admin's password (`adminpass!`)."
        write(d / "solution.md", sol(s, body))
    D["200"] = emit_200
