from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"WeakPassw0rd!"}

@app.route("/login", methods=["POST"])
def login():
    u=request.form.get("u",""); p=request.form.get("p","")
    if u not in USERS: return "user not found", 401
    if USERS[u] != p: return "wrong password", 401
    if u == "admin": return f"ok {FLAG}"
    return "ok"

@app.route("/")
def home(): return "POST /login (u,p)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
