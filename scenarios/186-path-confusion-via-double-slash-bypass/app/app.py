from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    # Naive proxy ACL only blocks /admin (single slash literal)
    if request.path == "/admin": return "blocked", 403

@app.route("//admin")
@app.route("/admin/")
def adm(): return FLAG

@app.route("/")
def home(): return "Try //admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
