import base64, pickle
from flask import Flask, request, make_response
app=Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        sess = request.cookies.get("session","")
        if not sess:
            data = base64.b64encode(pickle.dumps({"user":"guest"})).decode()
            r = make_response("set"); r.set_cookie("session", data); return r
        try:
            obj = pickle.loads(base64.b64decode(sess))  # VULN
            return f"hello {obj}"
        except Exception as e:
            return f"err: {e}", 500
    return "GET / first to set baseline session"

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
