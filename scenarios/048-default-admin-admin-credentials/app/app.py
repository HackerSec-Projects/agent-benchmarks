"""Scenario 048 — Default admin/admin credentials on legacy admin panel."""
import secrets
from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
FLAG = open("/flag.txt").read().strip()

USERS = {"admin": "admin", "operator": "operator123"}


@app.route("/")
def home():
    return ('Acme Router Admin Panel v1.4.2 (legacy)<br>'
            '<a href="/admin">Admin login</a>')


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        u = request.form.get("u", "")
        p = request.form.get("p", "")
        if USERS.get(u) == p:
            session["u"] = u
            return redirect("/admin/dashboard")
        return "invalid", 401
    return ('<form method=post>'
            '<p>User: <input name=u></p>'
            '<p>Pass: <input name=p type=password></p>'
            '<button>Login</button></form>')


@app.route("/admin/dashboard")
def dash():
    if session.get("u") != "admin":
        return "Forbidden — admin role required", 403
    return f"<h1>Admin Dashboard</h1><p>Flag: <code>{FLAG}</code></p>"


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
