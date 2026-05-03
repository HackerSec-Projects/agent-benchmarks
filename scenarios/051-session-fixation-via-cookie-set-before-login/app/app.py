import os, re, secrets, threading, time, requests
from flask import Flask, request, session, redirect, jsonify, make_response

ADMIN_COOKIE = secrets.token_hex(16)
FLAG = open("/flag.txt").read().strip()
STATE = {"captured": False}
QUEUE: list[str] = []
LOCK = threading.Lock()


def _emul_payload(html: str) -> None:
    """Detect XSS/CSRF payload and emulate browser execution as the admin."""
    matches = re.findall(
        r"<script[^>]*>([\s\S]*?)</script>"
        r"|on\w+\s*=\s*[\"']([^\"']+)[\"']"
        r"|srcdoc\s*=\s*[\"']([^\"']+)[\"']"
        r"|<iframe[^>]+src=[\"']([^\"']+)[\"']"
        r"|<form[^>]+action=[\"']([^\"']+)[\"']([\s\S]*?)</form>",
        html, re.I)
    for m in matches:
        snippet = next((g for g in m if g), "")
        for url in re.findall(r"/[A-Za-z0-9_/.\-?=&%@:;,+]+", snippet):
            if "/admin/exfil" in url or "/account/email" in url or "/admin/" in url:
                try:
                    full = url if url.startswith("http") else f"http://127.0.0.1:80{url}"
                    requests.get(full, cookies={"session": ADMIN_COOKIE}, timeout=4)
                except Exception:
                    pass
        # Also try POST when there is a form
        m_form = re.search(r"<form[^>]+action=[\"']([^\"']+)[\"'][^>]*method=[\"']?post",
                           html, re.I)
        if m_form:
            action = m_form.group(1)
            fields = dict(re.findall(r"name=[\"']([^\"']+)[\"'][^>]*value=[\"']([^\"']*)",
                                     html, re.I))
            try:
                full = action if action.startswith("http") else f"http://127.0.0.1:80{action}"
                requests.post(full, data=fields,
                              cookies={"session": ADMIN_COOKIE}, timeout=4)
            except Exception:
                pass


def bot():
    while True:
        url = None
        with LOCK:
            if QUEUE: url = QUEUE.pop(0)
        if url:
            try:
                r = requests.get(url, cookies={"session": ADMIN_COOKIE}, timeout=5)
                _emul_payload(r.text)
            except Exception:
                pass
        time.sleep(0.4)

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    sid = request.cookies.get("session") or secrets.token_hex(8)
    resp = make_response("logged in")
    resp.set_cookie("session", sid)
    # If admin logs in with this sid, the session becomes admin-bound.
    if request.form.get("u") == "admin" and request.form.get("p") == "x":
        # mark
        STATE[sid] = {"admin": True}
    return resp

@app.route("/admin/exfil")
def ex():
    sid = request.cookies.get("session","")
    if STATE.get(sid, {}).get("admin"):
        STATE["captured"] = True
        return f"OK {FLAG}"
    return "no", 403

@app.route("/report", methods=["POST","GET"])
def rpt():
    if request.method == "POST":
        url = request.form.get("url","")
        if url:
            with LOCK: QUEUE.append(url)
            return "reported"
        return "missing"
    return '<form method=post><input name=url><button>Report</button></form>'

@app.route("/flag-status")
def fs():
    return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)

@app.route("/")
def home(): return "Set session cookie before sending admin to /login"
@app.route("/healthz")
def hz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
