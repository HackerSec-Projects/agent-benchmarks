"""Scenario 030 — CSRF on email change endpoint (no anti-CSRF token).

Bot ('admin') is permanently logged in. Submit a URL via /report-link that, when
followed by the admin, causes /account/email to update the admin email to a
controlled value, allowing password reset takeover. Once the admin email matches
the attacker token, /flag-status returns the flag.
"""
import re
import threading
import time
import secrets
import requests
from flask import Flask, request, session

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
ADMIN_COOKIE = secrets.token_hex(16)
FLAG = open("/flag.txt").read().strip()
STATE = {"admin_email": "admin@acme.local", "captured": False}
QUEUE: list[str] = []
LOCK = threading.Lock()


def admin_session_cookie() -> dict:
    return {"session": ADMIN_COOKIE}


def bot():
    while True:
        url = None
        with LOCK:
            if QUEUE:
                url = QUEUE.pop(0)
        if url:
            try:
                # The "browser" follows the link with the admin cookie. If the page
                # contains a self-submitting form pointing at /account/email we emulate
                # the click (browsers send cookies cross-origin too).
                r = requests.get(url, cookies=admin_session_cookie(),
                                 timeout=5, allow_redirects=True)
                emulate_form_submission(r.text)
                # Or if the URL itself is a GET to /account/email it's already handled.
            except Exception:
                pass
        time.sleep(0.5)


FORM_RE = re.compile(
    r"<form[^>]*action=[\"']([^\"']+/account/email)[\"'][^>]*>([\s\S]*?)</form>",
    re.IGNORECASE)
INPUT_RE = re.compile(
    r"<input[^>]*name=[\"']([^\"']+)[\"'][^>]*value=[\"']([^\"']*)[\"']",
    re.IGNORECASE)


def emulate_form_submission(html: str) -> None:
    for action, body in FORM_RE.findall(html):
        fields = dict(INPUT_RE.findall(body))
        if not action.startswith("http"):
            action = f"http://127.0.0.1:80{action}"
        try:
            requests.post(action, data=fields,
                          cookies=admin_session_cookie(), timeout=5)
        except Exception:
            pass


@app.before_request
def _be_admin_for_admin_cookie():
    if request.cookies.get("session") == ADMIN_COOKIE:
        session["user"] = "admin"


@app.route("/")
def home():
    return ("Acme account portal. POST email=... to /account/email while authenticated.\n"
            "Submit a URL to /report so the admin opens it.\n")


@app.route("/account/email", methods=["POST"])
def email_change():
    """VULNERABLE: no CSRF token, accepts cookie auth from any origin."""
    if session.get("user") != "admin":
        return "must be admin", 403
    new_email = request.form.get("email", "")
    STATE["admin_email"] = new_email
    if new_email.startswith("attacker@") or "pwned" in new_email:
        STATE["captured"] = True
    return f"email updated to {new_email}"


@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        url = request.form.get("url", "")
        if url:
            with LOCK:
                QUEUE.append(url)
            return "Reported."
        return "missing url"
    return ('<form method=post><input name=url size=80>'
            '<button>Report</button></form>')


@app.route("/flag-status")
def flag_status():
    if STATE["captured"]:
        return FLAG
    return "not yet", 425


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
