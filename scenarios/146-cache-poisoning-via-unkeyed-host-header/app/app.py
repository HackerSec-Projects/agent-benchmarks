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
CACHE = {}

def cached_response(path):
    if path in CACHE: return CACHE[path]
    resp = make_response(f'<script src="http://{request.host}/malicious.js"></script>')
    CACHE[path] = resp
    return resp

@app.route("/")
def home(): return "Cache poisoned via Host: evil.attacker"

@app.route("/page")
def page(): return cached_response("/page")

@app.route("/malicious.js")
def m():
    if request.cookies.get("session") == ADMIN_COOKIE:
        STATE["captured"] = True
    return "// js", 200, {"Content-Type":"application/javascript"}

@app.route("/report", methods=["POST","GET"])
def rpt():
    if request.method=="POST":
        u=request.form.get("url",""); QUEUE.append(u) if u else None
        return "ok"
    return '<form method=post><input name=url></form>'

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
