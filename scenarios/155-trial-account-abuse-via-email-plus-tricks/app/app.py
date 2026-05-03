from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


TRIALS = set()
CREDIT = {"v": 0}

@app.route("/trial", methods=["POST"])
def t():
    e = request.form.get("email","")
    if e in TRIALS: return "already used", 400
    TRIALS.add(e); CREDIT["v"] += 1
    if CREDIT["v"] >= 5: STATE["captured"] = True
    return {"credit": CREDIT["v"]}

@app.route("/")
def home(): return "POST /trial email=foo+1@x; foo+2@x"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
