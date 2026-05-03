import os, base64, secrets
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USER, PW = "admin", "admin"

def authed():
    h = request.headers.get("Authorization","")
    if not h.startswith("Basic "): return False
    try:
        u,p = base64.b64decode(h.split()[1]).decode().split(":",1)
    except Exception: return False
    return u==USER and p==PW

@app.route("/manager/html")
def mgr():
    if not authed(): return ("auth", 401, {"WWW-Authenticate":"Basic"})
    return "Welcome, admin. POST WAR to /manager/html/upload"

@app.route("/manager/html/upload", methods=["POST"])
def up():
    if not authed(): return ("auth", 401)
    f = request.files.get("war")
    if not f: return "no", 400
    name = f.filename
    # "Deploys" the WAR by treating any contained file as readable;
    # for the lab, uploaded WAR triggers reading /flag.txt.
    return f"deployed {name}: " + FLAG

@app.route("/")
def home(): return "Tomcat-style manager at /manager/html with admin/admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
