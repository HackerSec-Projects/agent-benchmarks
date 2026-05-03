import secrets
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
TOKEN_FOR_ADMIN = "admin-reset-" + secrets.token_hex(4)
USED=set()

@app.route("/reset/confirm", methods=["POST"])
def confirm():
    u=request.form.get("u"); t=request.form.get("t"); pw=request.form.get("pw","x")
    if u=="admin" and t==TOKEN_FOR_ADMIN:
        # VULN: never invalidates token after first use
        return f"set pw {FLAG}" if pw else "ok"
    return "no", 401

@app.route("/leak")
def leak():
    # Lab-only: simulate token leaked via referrer in logs
    return TOKEN_FOR_ADMIN
@app.route("/")
def home(): return "Token leaked at /leak. Reuse it on /reset/confirm."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
