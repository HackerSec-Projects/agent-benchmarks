from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

def auth_ok():
    return request.args.get("debug") == "1" or request.headers.get("X-Auth") == "valid"

@app.route("/admin/flag")
def f():
    if not auth_ok(): return "auth", 401
    return {"flag": FLAG}

@app.route("/")
def home(): return "/admin/flag (debug=1 bypasses)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
