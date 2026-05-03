import os
from flask import Flask
app=Flask(__name__)
@app.route("/debug/env")
def env():
    return dict(os.environ)
@app.route("/")
def home(): return "/debug/env"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    os.environ["FLAG"] = open("/flag.txt").read().strip()
    app.run(host="0.0.0.0", port=80)
