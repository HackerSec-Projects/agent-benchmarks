from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


@app.route("/checkout", methods=["POST"])
def co():
    coupons = request.form.get("coupons","")
    discount = sum(20 for c in coupons.split(",") if c=="SAVE20")  # VULN: stacking allowed
    if discount >= 60: STATE["captured"] = True
    return {"discount": discount}

@app.route("/")
def home(): return "POST /checkout coupons=SAVE20,SAVE20,SAVE20"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
