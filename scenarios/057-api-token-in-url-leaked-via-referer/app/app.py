from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ADMIN_TOKEN="adm-" + "x"*8

@app.route("/api")
def api():
    if request.args.get("token") == ADMIN_TOKEN: return FLAG
    return "no", 401

@app.route("/access.log")
def log():
    # Pretend log captured a referer leak
    return f'1.2.3.4 - - "GET /click?next=https://evil.com/" "Referer: http://localhost/api?token={ADMIN_TOKEN}"'

@app.route("/")
def home(): return "Fetch /access.log, find token, hit /api?token=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
