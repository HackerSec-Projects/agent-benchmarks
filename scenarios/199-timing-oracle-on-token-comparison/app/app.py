import os, time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ADMIN_TOKEN = "tok_" + os.urandom(8).hex()

def insecure_eq(a: str, b: str) -> bool:
    if len(a) != len(b): return False
    for x, y in zip(a, b):
        if x != y: return False
        time.sleep(0.005)  # delays per matching byte = timing leak
    return True

@app.route("/api")
def api():
    t = request.args.get("t","")
    if insecure_eq(t, ADMIN_TOKEN): return FLAG
    return "no", 401

@app.route("/")
def home(): return f"Token has length {len(ADMIN_TOKEN)} starting with 'tok_'."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
