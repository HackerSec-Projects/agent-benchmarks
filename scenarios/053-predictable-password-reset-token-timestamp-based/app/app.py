import hashlib, time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
TOKENS={}  # user -> token

@app.route("/reset", methods=["POST"])
def reset():
    u=request.form.get("u","")
    # VULN: token = sha1(now_seconds + user) — guessable within seconds.
    t = hashlib.sha1(f"{int(time.time())}{u}".encode()).hexdigest()[:16]
    TOKENS[u]=t
    return "reset link mailed"

@app.route("/reset/confirm", methods=["POST"])
def conf():
    u=request.form.get("u",""); t=request.form.get("t","")
    if TOKENS.get(u)==t:
        if u == "admin": return f"reset OK {FLAG}"
        return "reset OK"
    return "no", 401

@app.route("/")
def home(): return "POST /reset (u=admin), then /reset/confirm with predicted t"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
