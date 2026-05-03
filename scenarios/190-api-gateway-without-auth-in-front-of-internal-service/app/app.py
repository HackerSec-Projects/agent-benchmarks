from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/v1/internal/flag")
def f(): return FLAG

@app.route("/")
def home(): return "/v1/internal/flag (no auth)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
