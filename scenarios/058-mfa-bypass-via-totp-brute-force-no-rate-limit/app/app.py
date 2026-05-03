import time, hashlib
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
def totp_now():
    bucket = int(time.time()) // 30
    return f"{int(hashlib.sha1(str(bucket).encode()).hexdigest(),16) % 1000000:06d}"

@app.route("/mfa", methods=["POST"])
def mfa():
    code = request.form.get("code","")
    if code == totp_now():
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "POST /mfa code=<6 digits>. No rate limit."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
