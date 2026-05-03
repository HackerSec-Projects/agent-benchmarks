import os
from flask import Flask, request, session
app=Flask(__name__); app.secret_key="dev"
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"x"}

@app.route("/login", methods=["POST"])
def login():
    if USERS.get(request.form.get("u")) == request.form.get("p"):
        session["u"]=request.form["u"]; return "ok"
    return "no", 401

@app.route("/admin/users")
def adm():
    if "u" not in session: return "auth", 401
    # VULN: no role check
    return {"users": list(USERS.keys()), "flag": FLAG}

@app.route("/")
def home(): return "POST /login then GET /admin/users"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
