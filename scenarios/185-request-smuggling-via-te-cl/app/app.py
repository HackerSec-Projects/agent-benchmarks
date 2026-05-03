from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/", methods=["POST","GET"])
def home():
    body = request.get_data(as_text=True)
    cl = int(request.headers.get("Content-Length","0") or "0")
    te = request.headers.get("Transfer-Encoding","")
    # Inverse of CL.TE: front-end TE-aware, back-end CL-aware.
    if cl > 0 and "/admin/flag" in body[:cl]:
        return FLAG
    return "Acme front page"

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
