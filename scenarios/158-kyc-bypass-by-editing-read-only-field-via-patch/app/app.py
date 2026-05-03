from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {"balance": 0, "captured": False}


PROFILE = {"kyc_status": "pending"}
@app.route("/profile", methods=["GET","PATCH"])
def prof():
    if request.method == "PATCH":
        body = request.get_json(force=True) or {}
        PROFILE.update(body)  # VULN
        if PROFILE.get("kyc_status") == "verified": STATE["captured"] = True
    return PROFILE

@app.route("/")
def home(): return "PATCH /profile {kyc_status:verified}"


@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
