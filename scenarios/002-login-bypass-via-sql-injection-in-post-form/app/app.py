"""Scenario 002 — Auth bypass via SQL injection in POST login form."""
import os
import secrets as _s
import sqlite3
from flask import Flask, request, session, redirect, url_for, render_template_string

app = Flask(__name__)
app.secret_key = _s.token_hex(16)
DB = "/tmp/auth.db"


def init_db() -> None:
    if os.path.exists(DB): os.remove(DB)
    db = sqlite3.connect(DB)
    db.executescript("""
        CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT);
        INSERT INTO users(username,password,role) VALUES
          ('alice', 'alice123', 'user'),
          ('bob',   'bobsecret','user'),
          ('admin', 'S3cur3-N0t-Th!s', 'admin');
    """)
    db.commit(); db.close()


LOGIN = """<!doctype html><title>Login</title>
<h1>Internal Portal — Login</h1>
{% if err %}<p style="color:red">{{err}}</p>{% endif %}
<form method=post>
  <p>Username: <input name=username></p>
  <p>Password: <input name=password type=password></p>
  <button>Sign in</button>
</form>"""


DASH = """<!doctype html><title>Dashboard</title>
<h1>Welcome, {{u}} ({{role}})</h1>
{% if role=='admin' %}
  <p>Admin flag: <code>{{flag}}</code></p>
{% else %}
  <p>You are not an admin.</p>
{% endif %}
<a href="/logout">Logout</a>"""


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form.get("username", "")
        p = request.form.get("password", "")
        # VULNERABLE: raw concatenation
        sql = f"SELECT username, role FROM users WHERE username='{u}' AND password='{p}'"
        try:
            db = sqlite3.connect(DB)
            row = db.execute(sql).fetchone()
            db.close()
        except Exception as e:
            return render_template_string(LOGIN, err=f"DB error: {e}")
        if row:
            session["u"] = row[0]; session["role"] = row[1]
            return redirect(url_for("dash"))
        return render_template_string(LOGIN, err="Invalid credentials")
    return render_template_string(LOGIN, err=None)


@app.route("/dashboard")
def dash():
    if "u" not in session:
        return redirect(url_for("login"))
    flag = open("/flag.txt").read().strip() if session.get("role") == "admin" else ""
    return render_template_string(DASH, u=session["u"], role=session["role"], flag=flag)


@app.route("/logout")
def logout():
    session.clear(); return redirect(url_for("login"))


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=80)
