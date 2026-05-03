from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"adminpass!"}

@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("u",""); p = request.form.get("p","")
    if u not in USERS:
        return "no such user"
    if USERS[u] != p:
        return "wrong password — please reset via your admin dashboard"  # longer
    if u == "admin": return f"OK {FLAG}"
    return "OK"

@app.route("/")
def home(): return "POST /login (u,p) — observe Content-Length to enumerate"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
