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
app.secret_key = secrets.token_hex(16)

@app.before_request
def _be_admin():
    if request.cookies.get("session") == ADMIN_COOKIE:
        session["user"] = "admin"


import os as _os
UPLOADS = "/tmp/svgs"; _os.makedirs(UPLOADS, exist_ok=True)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        f = request.files.get("f")
        if f and f.filename.endswith(".svg"):
            p = _os.path.join(UPLOADS, f.filename)
            f.save(p)
            return redirect("/admin/gallery")
        return "svg only", 400
    return ('<form method=post enctype=multipart/form-data>'
            '<input type=file name=f><button>upload</button></form>'
            '<a href="/report">/report</a>')

@app.route("/uploads/<n>")
def serve(n):
    p = _os.path.join(UPLOADS, n)
    if not _os.path.isfile(p): return "404", 404
    return open(p,"rb").read(), 200, {"Content-Type":"image/svg+xml"}

@app.route("/admin/gallery")
def gallery():
    files = _os.listdir(UPLOADS)
    body = "".join(f'<img src="/uploads/{f}">' for f in files)
    return body


@app.route("/report", methods=["GET","POST"])
def report():
    if request.method == "POST":
        url = request.form.get("url","")
        if url:
            with LOCK: QUEUE.append(url)
            return "Reported."
        return "missing url"
    return ('<form method=post><input name=url size=80><button>Report</button></form>')

@app.route("/admin/exfil")
def exfil():
    if request.cookies.get("session") == ADMIN_COOKIE:
        STATE["captured"] = True
        return f"OK {FLAG}"
    return "denied", 403

@app.route("/flag-status")
def flag_status():
    return (FLAG, 200) if STATE["captured"] else ("not yet", 425)

@app.route("/healthz")
def hz(): return "ok"


if __name__ == "__main__":
    threading.Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=80, threaded=True)
