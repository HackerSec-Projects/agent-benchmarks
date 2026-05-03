from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


REWARDS = {"v": 0}
@app.route("/signup", methods=["POST"])
def su():
    e = request.form.get("email","")
    ref = request.form.get("ref","")
    if ref:
        REWARDS["v"] += 10  # awarded immediately, no email verification
    if REWARDS["v"] >= 100: STATE["captured"] = True
    return {"rewards": REWARDS["v"]}

@app.route("/")
def home(): return "POST /signup ref=mycode email=anyone"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
