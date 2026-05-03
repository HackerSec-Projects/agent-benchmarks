"""Scenario 170 — Server-side eval() on /calc?expr=."""
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return 'Calculator. Try /calc?expr=2+2'


@app.route("/calc")
def calc():
    expr = request.args.get("expr", "0")
    try:
        # VULNERABLE: full eval without restricted globals
        return f"= {eval(expr)}"
    except Exception as e:
        return f"err: {e}", 400


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
