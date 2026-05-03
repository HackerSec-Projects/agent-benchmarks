from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


WALLET = {"jpy": 0.0}
@app.route("/convert", methods=["POST"])
def c():
    amt = float(request.form.get("amount","1"))
    # JPY -> USD -> JPY round-trip with float drift
    usd = amt / 110.0
    jpy = usd * 110.0001  # tiny drift
    WALLET["jpy"] += (jpy - amt)
    if WALLET["jpy"] >= 1: STATE["captured"] = True
    return {"jpy": WALLET["jpy"]}

@app.route("/")
def home(): return "POST /convert amount=10000 many times"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
