import hashlib
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"admin": hashlib.md5(b"qwerty").hexdigest()}

@app.route("/backup.sql")
def bk(): return f"INSERT INTO users(name,hash) VALUES('admin','{USERS['admin']}');"

@app.route("/login", methods=["POST"])
def login():
    if hashlib.md5(request.form.get("p","").encode()).hexdigest() == USERS.get(request.form.get("u","")):
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "GET /backup.sql for hash; admin password is in rockyou top-100"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
