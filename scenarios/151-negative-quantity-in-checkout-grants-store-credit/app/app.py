from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


@app.route("/cart/add", methods=["POST"])
def add():
    qty = float(request.form.get("qty","1"))
    STATE["balance"] += -qty * 10  # subtract from total = credit if qty negative
    if STATE["balance"] < -1000:
        STATE["captured"] = True
    return {"balance": STATE["balance"]}

@app.route("/")
def home(): return "POST /cart/add qty=-1000"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
