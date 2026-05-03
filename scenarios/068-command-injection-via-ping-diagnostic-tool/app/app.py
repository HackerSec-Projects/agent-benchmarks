"""Scenario 068 — Command injection via ping diagnostic."""
import os
from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return ("Network Diagnostics<br>"
            'Try: <a href="/tools/ping?host=127.0.0.1">/tools/ping?host=127.0.0.1</a>')


@app.route("/tools/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # VULNERABLE: shell=True with user input concatenated
    out = os.popen(f"ping -c 1 -W 1 {host} 2>&1").read()
    return f"<pre>{out}</pre>"


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
