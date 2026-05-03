from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


@app.route("/cart/total")
def total():
    sub = float(request.args.get("sub","100"))
    ship = float(request.args.get("shipping_cost","10"))  # VULN
    t = sub + ship
    if t < 0: STATE["captured"] = True
    return {"total": t}

@app.route("/")
def home(): return "/cart/total?sub=100&shipping_cost=-1000"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
