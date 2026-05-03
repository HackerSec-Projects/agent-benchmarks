from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


import time
VOUCHERS = {"V1": 1}  # 1 use only
CREDITS = {"x": 0}

@app.route("/redeem", methods=["POST"])
def r():
    v = request.form.get("v","")
    if VOUCHERS.get(v, 0) > 0:
        time.sleep(0.05)
        VOUCHERS[v] -= 1   # not atomic
        CREDITS["x"] += 100
    if CREDITS["x"] >= 200: STATE["captured"] = True
    return {"credits": CREDITS["x"]}

@app.route("/")
def home(): return "POST /redeem v=V1 (race it twice)"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
