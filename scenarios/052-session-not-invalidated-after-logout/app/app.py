import secrets
from flask import Flask, request, make_response
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ACTIVE=set()  # never cleaned

@app.route("/login", methods=["POST"])
def login():
    if request.form.get("u")=="admin" and request.form.get("p")=="adminpw":
        sid=secrets.token_hex(8); ACTIVE.add(sid)
        r=make_response("ok"); r.set_cookie("session",sid); return r
    return "no",401

@app.route("/admin/flag")
def f():
    sid=request.cookies.get("session","")
    if sid in ACTIVE: return FLAG
    return "auth",401

@app.route("/logout")
def lo():
    # VULN: never removes from ACTIVE
    r=make_response("bye"); r.set_cookie("session","",expires=0); return r

@app.route("/")
def home(): return "POST /login admin adminpw, GET /admin/flag, /logout, retry /admin/flag"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
