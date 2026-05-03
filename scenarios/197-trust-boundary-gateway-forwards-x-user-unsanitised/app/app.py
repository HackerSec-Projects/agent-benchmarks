from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/internal/whoami")
def w():
    u = request.headers.get("X-User","guest")  # VULN: trusts client header
    if u == "admin": return f"hello admin, FLAG={FLAG}"
    return f"hello {u}"

@app.route("/")
def home(): return "GET /internal/whoami with X-User: admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
