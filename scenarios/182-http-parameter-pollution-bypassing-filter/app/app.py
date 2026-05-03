from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    # ACL reads first ?role; app reads last
    roles = request.args.getlist("role")
    if roles and roles[0] == "admin":
        return "blocked", 403

@app.route("/admin")
def adm():
    roles = request.args.getlist("role")
    if roles and roles[-1] == "admin":
        return FLAG
    return "no", 403

@app.route("/")
def home(): return "/admin?role=user&role=admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
