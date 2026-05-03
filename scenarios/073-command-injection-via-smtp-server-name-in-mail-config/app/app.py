import os
from flask import Flask, request
app=Flask(__name__)

@app.route("/mail/test", methods=["POST"])
def t():
    server = request.form.get("smtp","localhost")
    out = os.popen(f"timeout 1 nc -zv {server} 25 2>&1; echo done").read()
    return f"<pre>{out}</pre>"

@app.route("/")
def home(): return "POST /mail/test smtp=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
