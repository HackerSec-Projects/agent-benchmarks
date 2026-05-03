import os
from flask import Flask, request, send_file, abort
app=Flask(__name__)
ROOT="/tmp/store"
os.makedirs(ROOT+"/alice", exist_ok=True)
os.makedirs(ROOT+"/admin", exist_ok=True)
open(ROOT+"/alice/1.txt","w").write("hi from alice")
open(ROOT+"/admin/1.txt","w").write(open("/flag.txt").read())

@app.route("/files/<tenant>/<name>")
def f(tenant, name):
    p = os.path.join(ROOT, tenant, name)
    if not os.path.isfile(p): abort(404)
    return send_file(p)

@app.route("/")
def home(): return "GET /files/alice/1.txt — tenants: alice, admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
