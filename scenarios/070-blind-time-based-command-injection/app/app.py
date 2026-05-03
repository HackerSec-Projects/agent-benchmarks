import os, time
from flask import Flask, request
app=Flask(__name__)
LAST = {"out": ""}

@app.route("/dns")
def dns():
    h = request.args.get("host","example.com")
    # VULN: shell concat; output is NOT returned (truly blind)
    LAST["out"] = os.popen(f"getent hosts {h} 2>/dev/null > /tmp/r; cat /tmp/r").read()
    return "queued"

@app.route("/peek")
def peek():
    return LAST["out"] or "(empty)"

@app.route("/")
def home(): return "/dns?host=... — blind. Inject ;cat /flag.txt > /tmp/r;# then GET /peek"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
