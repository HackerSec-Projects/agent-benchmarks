from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/")
def home():
    if request.headers.get("X-TLS-Version","TLSv1.2") == "TLSv1.0":
        return FLAG
    return "Negotiate TLSv1.0 to get the flag (lab uses X-TLS-Version header)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
