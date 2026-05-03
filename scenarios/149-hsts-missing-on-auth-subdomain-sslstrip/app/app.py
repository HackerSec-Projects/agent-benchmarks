from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/check")
def c():
    # Lab: server returns FLAG only if X-Forwarded-Proto is http (i.e., no HSTS strip)
    if request.headers.get("X-Forwarded-Proto","http") == "http":
        return FLAG
    return "https"

@app.route("/")
def home(): return "GET /check with X-Forwarded-Proto: http"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
