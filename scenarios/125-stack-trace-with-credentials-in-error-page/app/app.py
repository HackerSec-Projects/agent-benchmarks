from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/checkout")
def co():
    code = request.args.get("code","")
    secret_in_local = FLAG  # local var captured in trace
    if not code:
        # Trigger an exception that re-renders locals (development debug page)
        try:
            raise ValueError(f"missing 'code' [debug={secret_in_local}]")
        except ValueError as e:
            return f"<pre>{e}</pre>", 500
    return "ok"

@app.route("/")
def home(): return "/checkout (no code -> verbose error)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
