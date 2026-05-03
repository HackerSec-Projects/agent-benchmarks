from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
WALLET = {"v": 0}

@app.route("/webhook", methods=["POST"])
def wh():
    body = request.get_json(force=True) or {}
    if body.get("event") == "credit":
        WALLET["v"] += body.get("amount", 0)
    return "ok"

@app.route("/balance")
def bal():
    if WALLET["v"] >= 1000: return FLAG
    return f"balance: {WALLET['v']}"

@app.route("/")
def home(): return 'POST /webhook {"event":"credit","amount":2000}'
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
