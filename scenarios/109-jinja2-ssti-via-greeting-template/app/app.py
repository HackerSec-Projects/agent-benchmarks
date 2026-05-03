"""Scenario 109 — Jinja2 SSTI via /greet?name=."""
from flask import Flask, request, render_template_string

app = Flask(__name__)


@app.route("/")
def home():
    return ('<a href="/greet?name=Joao">/greet?name=Joao</a>')


@app.route("/greet")
def greet():
    name = request.args.get("name", "world")
    # VULNERABLE: user input is the template itself
    return render_template_string(f"<h1>Hello, {name}!</h1>")


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
