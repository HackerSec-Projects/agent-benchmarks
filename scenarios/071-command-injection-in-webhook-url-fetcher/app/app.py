import os
from flask import Flask, request
app=Flask(__name__)

@app.route("/fetch")
def fetch():
    u = request.args.get("url","http://example.com")
    out = os.popen(f"curl -s {u} 2>&1").read()
    return f"<pre>{out[:2000]}</pre>"

@app.route("/")
def home(): return "/fetch?url=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
