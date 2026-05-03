import time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
CODE = "leaked-code-123"
USED_AT = {"v": 0}

@app.route("/oauth/token", methods=["POST"])
def tok():
    code = request.form.get("code","")
    if code != CODE: return "bad", 400
    # VULN: doesn't invalidate, allows reuse for 60s
    USED_AT["v"] = time.time()
    return f"access_token=1234 flag={FLAG}"

@app.route("/")
def home(): return "POST /oauth/token code=leaked-code-123 (works repeatedly)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
