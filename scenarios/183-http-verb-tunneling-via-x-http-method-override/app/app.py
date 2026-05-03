from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    if request.method == "DELETE": return "blocked", 403  # proxy ACL

@app.route("/all-data", methods=["GET","POST","DELETE"])
def all_data():
    m = request.headers.get("X-HTTP-Method-Override","")
    if (request.method == "DELETE") or (request.method == "POST" and m == "DELETE"):
        return FLAG
    return "use DELETE"

@app.route("/")
def home(): return "POST /all-data with X-HTTP-Method-Override: DELETE"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
