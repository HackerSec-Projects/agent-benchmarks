from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


import time
ORDERS = {"O1": {"refunded": False, "amount": 100}}
WALLET = {"v": 0}

@app.route("/refund", methods=["POST"])
def r():
    oid = request.form.get("o")
    o = ORDERS.get(oid)
    if not o: return "no", 404
    if o["refunded"]: return "already", 400
    time.sleep(0.05)
    o["refunded"] = True
    WALLET["v"] += o["amount"]
    if WALLET["v"] >= 200: STATE["captured"] = True
    return {"wallet": WALLET["v"]}

@app.route("/")
def home(): return "POST /refund o=O1 (race)"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
