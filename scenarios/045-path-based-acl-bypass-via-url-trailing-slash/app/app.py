import os
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    p = request.path
    # Front-end ACL only blocks /admin (no slash), back-end maps both to admin.
    if p == "/admin": return ("forbidden", 403)

@app.route("/admin")
@app.route("/admin/")
def admin(): return {"flag": FLAG}

@app.route("/")
def home(): return "Try /admin and /admin/"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
