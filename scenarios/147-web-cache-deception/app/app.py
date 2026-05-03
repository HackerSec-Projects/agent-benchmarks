import time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
CACHE={}

@app.route("/account")
def account():
    sess = request.cookies.get("session","")
    body = f"hello {sess} — your flag is {FLAG}" if sess else "hello guest"
    # naive cache: caches by path, even if path ends with .css
    if request.path.endswith(".css"):
        CACHE[request.path] = body
    return body

@app.route("/account/profile.css")
def cssed():
    if request.path in CACHE: return CACHE[request.path]
    return account()

@app.route("/cache/<path:p>")
def show(p): return CACHE.get("/"+p, "no")

@app.route("/")
def home(): return "Visit /account/profile.css with admin session, then /cache/account/profile.css"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
