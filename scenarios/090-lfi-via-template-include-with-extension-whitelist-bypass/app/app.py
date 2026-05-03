import os
from flask import Flask, request
app=Flask(__name__); TPL="/tmp/tpl"; os.makedirs(TPL, exist_ok=True)
open(TPL+"/home.html","w").write("Welcome")

@app.route("/")
def page():
    name = request.args.get("page","home")
    p = os.path.join(TPL, name + ".html")
    try: return open(p).read()
    except Exception as e: return f"err: {e}", 500

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
