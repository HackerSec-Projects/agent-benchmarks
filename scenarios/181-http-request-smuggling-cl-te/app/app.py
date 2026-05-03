from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/", methods=["POST","GET"])
def home():
    body = request.get_data(as_text=True)
    cl = int(request.headers.get("Content-Length","0") or "0")
    te = request.headers.get("Transfer-Encoding","")
    # Lab models the front-end as Content-Length aware, back-end as TE-aware.
    # If the body contains a smuggled "GET /admin/flag HTTP/1.1" we serve it.
    if "te" in te.lower() and "/admin/flag" in body:
        return FLAG
    return "Acme front page"

@app.route("/admin/flag")
def f():
    if request.headers.get("X-Internal","") == "yes": return FLAG
    return "no", 403

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
