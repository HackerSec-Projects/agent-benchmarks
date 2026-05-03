"""Scenario 084 — Path traversal in file download."""
import os
from flask import Flask, request, send_file, abort

app = Flask(__name__)
BASE = "/var/www/files"


@app.route("/")
def home():
    return ('Acme Reports<br>'
            '<a href="/download?file=q1.txt">q1.txt</a><br>'
            '<a href="/download?file=marketing.txt">marketing.txt</a>')


@app.route("/download")
def download():
    f = request.args.get("file", "")
    # VULNERABLE: simple concatenation, no normalisation
    path = os.path.join(BASE, f)
    if not os.path.isfile(path):
        abort(404)
    return send_file(path)


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
