from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


@app.route("/order", methods=["POST"])
def o():
    if request.form.get("paid") == "1":
        STATE["captured"] = True
        return "order placed"
    return "pay first", 402

@app.route("/")
def home(): return "POST /order paid=1"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
