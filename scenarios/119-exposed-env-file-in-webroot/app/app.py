"""Scenario 119 — .env file accidentally served from web root."""
from flask import Flask, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="/")


@app.route("/")
def home():
    return ('Acme Corp landing page<br>'
            '<a href="/about">about</a>')


@app.route("/about")
def about():
    return "About: Acme Corp, leading suppliers of bad ops hygiene."


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
