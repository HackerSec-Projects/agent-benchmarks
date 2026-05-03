import requests, urllib.parse
from flask import Flask, request
app = Flask(__name__)

@app.route("/import")
def imp():
    u = request.args.get("source","")
    if u.startswith("file://"):
        try:
            return open(u[7:]).read()
        except Exception as e: return f"err: {e}", 500
    try:
        return requests.get(u, timeout=3).text
    except Exception as e: return f"err: {e}", 502

@app.route("/")
def home(): return "/import?source=file:///flag.txt"
@app.route("/healthz")
def hz(): return "ok"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
