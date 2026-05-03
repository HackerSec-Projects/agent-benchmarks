from flask import Flask, request
from mako.template import Template
app=Flask(__name__)

@app.route("/report")
def r():
    t = request.args.get("t","Hello ${name}")
    try:
        return Template(t).render(name="user")  # VULN: user-controlled template
    except Exception as e:
        return f"err: {e}", 500

@app.route("/")
def home(): return "/report?t=${...} (Mako; <% import os %> works inside)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
