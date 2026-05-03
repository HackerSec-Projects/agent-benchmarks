from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"admin":"Password123"}

@app.route("/login", methods=["POST"])
def login():
    if USERS.get(request.form.get("u")) == request.form.get("p"):
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "POST /login (u,p) — no rate limit"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
