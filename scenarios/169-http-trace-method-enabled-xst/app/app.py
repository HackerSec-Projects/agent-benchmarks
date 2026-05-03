from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/secret", methods=["GET","TRACE"])
def s_():
    if request.method == "TRACE":
        # Echo the request including any sensitive header
        h = "\n".join(f"{k}: {v}" for k,v in request.headers.items())
        return h + "\n" + FLAG
    return "use TRACE method"

@app.route("/")
def home(): return "TRACE /secret"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
