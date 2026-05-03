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

@app.route("/api/me")
def me():
    if request.cookies.get("session") == ADMIN_COOKIE:
        return {"name":"admin","flag": FLAG}
    return {"name":"guest"}

@app.after_request
def cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = request.headers.get("Origin","*")
    resp.headers["Access-Control-Allow-Credentials"] = "true"
    return resp

@app.route("/admin/exfil")
def ex():
    if request.args.get("flag","").startswith("FLAG{"): STATE["captured"] = True; return "ok"
    return "no", 403

@app.route("/report", methods=["GET","POST"])
def rpt():
    if request.method == "POST":
        url = request.form.get("url","")
        if url:
            with LOCK: QUEUE.append(url)
            return "ok"
        return "miss"
    return '<form method=post><input name=url><button>R</button></form>'

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/")
def home(): return "Open CORS with creds — fetch /api/me from attacker page and exfil"
@app.route("/healthz")
def hz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
