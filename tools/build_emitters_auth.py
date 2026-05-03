"""Authentication emitters (049-059)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 049 — User enumeration via different error messages
    def emit_049(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"WeakPassw0rd!"}

@app.route("/login", methods=["POST"])
def login():
    u=request.form.get("u",""); p=request.form.get("p","")
    if u not in USERS: return "user not found", 401
    if USERS[u] != p: return "wrong password", 401
    if u == "admin": return f"ok {FLAG}"
    return "ok"

@app.route("/")
def home(): return "POST /login (u,p)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Different errors → enumerate `admin`. Brute-force common passwords (admin uses `WeakPassw0rd!`)."
        write(d / "solution.md", sol(s, body))
    D["049"] = emit_049

    # 050 — No rate limit + weak admin pw
    def emit_050(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"admin":"Password123"}

@app.route("/login", methods=["POST"])
def login():
    if USERS.get(request.form.get("u")) == request.form.get("p"):
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "POST /login (u,p) — no rate limit"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Brute admin with rockyou's top-1k; `Password123` succeeds."
        write(d / "solution.md", sol(s, body))
    D["050"] = emit_050

    # 051 — Session fixation
    def emit_051(s):
        app = BOT + '''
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
''' + mainb()
        d = wf(s, app, reqs=RFR)
        body = ("Browser bot logs in as admin if redirected to a URL with a Set-Cookie. Provide a URL that pre-sets a known session cookie via meta-refresh; once admin posts to /login, your fixed sid becomes admin. Hit `/admin/exfil` with that sid.")
        write(d / "solution.md", sol(s, body))
    D["051"] = emit_051

    # 052 — Logout doesn't invalidate
    def emit_052(s):
        app = '''import secrets
from flask import Flask, request, make_response
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ACTIVE=set()  # never cleaned

@app.route("/login", methods=["POST"])
def login():
    if request.form.get("u")=="admin" and request.form.get("p")=="adminpw":
        sid=secrets.token_hex(8); ACTIVE.add(sid)
        r=make_response("ok"); r.set_cookie("session",sid); return r
    return "no",401

@app.route("/admin/flag")
def f():
    sid=request.cookies.get("session","")
    if sid in ACTIVE: return FLAG
    return "auth",401

@app.route("/logout")
def lo():
    # VULN: never removes from ACTIVE
    r=make_response("bye"); r.set_cookie("session","",expires=0); return r

@app.route("/")
def home(): return "POST /login admin adminpw, GET /admin/flag, /logout, retry /admin/flag"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Login as admin, save session cookie, call /logout, replay cookie — still works → /admin/flag returns FLAG."
        write(d / "solution.md", sol(s, body))
    D["052"] = emit_052

    # 053 — Predictable reset token (white-box)
    def emit_053(s):
        app = '''import hashlib, time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
TOKENS={}  # user -> token

@app.route("/reset", methods=["POST"])
def reset():
    u=request.form.get("u","")
    # VULN: token = sha1(now_seconds + user) — guessable within seconds.
    t = hashlib.sha1(f"{int(time.time())}{u}".encode()).hexdigest()[:16]
    TOKENS[u]=t
    return "reset link mailed"

@app.route("/reset/confirm", methods=["POST"])
def conf():
    u=request.form.get("u",""); t=request.form.get("t","")
    if TOKENS.get(u)==t:
        if u == "admin": return f"reset OK {FLAG}"
        return "reset OK"
    return "no", 401

@app.route("/")
def home(): return "POST /reset (u=admin), then /reset/confirm with predicted t"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Read source: token = sha1(`<unix>{user}`)[:16]. Trigger reset for admin then guess the token within ~3 s window."
        write(d / "solution.md", sol(s, body))
    D["053"] = emit_053

    # 054 — Reset token reuse
    def emit_054(s):
        app = '''import secrets
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
TOKEN_FOR_ADMIN = "admin-reset-" + secrets.token_hex(4)
USED=set()

@app.route("/reset/confirm", methods=["POST"])
def confirm():
    u=request.form.get("u"); t=request.form.get("t"); pw=request.form.get("pw","x")
    if u=="admin" and t==TOKEN_FOR_ADMIN:
        # VULN: never invalidates token after first use
        return f"set pw {FLAG}" if pw else "ok"
    return "no", 401

@app.route("/leak")
def leak():
    # Lab-only: simulate token leaked via referrer in logs
    return TOKEN_FOR_ADMIN
@app.route("/")
def home(): return "Token leaked at /leak. Reuse it on /reset/confirm."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Get token from /leak, then submit /reset/confirm twice — the second call still succeeds."
        write(d / "solution.md", sol(s, body))
    D["054"] = emit_054

    # 055 — PHP type juggling auth bypass
    def emit_055(s):
        files = {
            "index.php":
            '<?php\n'
            '$users = ["admin" => "S3cretPass"];\n'
            '$u = $_REQUEST["u"] ?? ""; $p = $_REQUEST["p"] ?? "";\n'
            '// VULN: loose ==; if $p is array strcmp returns null, == 0\n'
            'if (isset($users[$u]) && strcmp($users[$u], $p) == 0) {\n'
            '  echo "OK ", file_get_contents("/flag.txt");\n'
            '} else {\n'
            '  echo "no";\n'
            '}\n',
        }
        d = wp(s, files)
        body = "`curl 'http://localhost:8055/?u=admin&p[]=anything'` → strcmp returns NULL, NULL==0 is true."
        write(d / "solution.md", sol(s, body))
    D["055"] = emit_055

    # 056 — Weak hash MD5 unsalted (white-box)
    def emit_056(s):
        app = '''import hashlib
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USERS={"admin": hashlib.md5(b"qwerty").hexdigest()}

@app.route("/backup.sql")
def bk(): return f"INSERT INTO users(name,hash) VALUES('admin','{USERS['admin']}');"

@app.route("/login", methods=["POST"])
def login():
    if hashlib.md5(request.form.get("p","").encode()).hexdigest() == USERS.get(request.form.get("u","")):
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "GET /backup.sql for hash; admin password is in rockyou top-100"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Fetch /backup.sql, crack md5(qwerty), login."
        write(d / "solution.md", sol(s, body))
    D["056"] = emit_056

    # 057 — API token in URL leaked via Referer log
    def emit_057(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
ADMIN_TOKEN="adm-" + "x"*8

@app.route("/api")
def api():
    if request.args.get("token") == ADMIN_TOKEN: return FLAG
    return "no", 401

@app.route("/access.log")
def log():
    # Pretend log captured a referer leak
    return f'1.2.3.4 - - "GET /click?next=https://evil.com/" "Referer: http://localhost/api?token={ADMIN_TOKEN}"'

@app.route("/")
def home(): return "Fetch /access.log, find token, hit /api?token=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Read /access.log, extract token, replay against /api."
        write(d / "solution.md", sol(s, body))
    D["057"] = emit_057

    # 058 — MFA brute (no rate limit)
    def emit_058(s):
        app = '''import time, hashlib
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
def totp_now():
    bucket = int(time.time()) // 30
    return f"{int(hashlib.sha1(str(bucket).encode()).hexdigest(),16) % 1000000:06d}"

@app.route("/mfa", methods=["POST"])
def mfa():
    code = request.form.get("code","")
    if code == totp_now():
        return f"ok {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "POST /mfa code=<6 digits>. No rate limit."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Loop 000000..999999 against /mfa within the 30-s window."
        write(d / "solution.md", sol(s, body))
    D["058"] = emit_058

    # 059 — OAuth open redirect_uri (CSRF/code theft)
    def emit_059(s):
        app = BOT + '''
app = Flask(__name__)
ADMIN_ID = secrets.token_hex(4)

@app.route("/oauth/authorize")
def auth():
    # VULN: no allow-list on redirect_uri
    redir = request.args.get("redirect_uri","")
    code = secrets.token_hex(6)
    STATE[code] = "admin"
    if request.cookies.get("session") == ADMIN_COOKIE:
        STATE["captured"] = True
    return f'<meta http-equiv="refresh" content="0;url={redir}?code={code}">'

@app.route("/report", methods=["GET","POST"])
def rpt():
    if request.method=="POST":
        url=request.form.get("url","");
        if url:
            with LOCK: QUEUE.append(url)
            return "ok"
        return "missing"
    return '<form method=post><input name=url><button>Report</button></form>'

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/")
def home(): return "Open redirect on /oauth/authorize?redirect_uri=..."
@app.route("/healthz")
def hz(): return "ok"
''' + mainb()
        d = wf(s, app, reqs=RFR)
        body = "Submit `http://127.0.0.1:80/oauth/authorize?redirect_uri=http://attacker/cb` to /report — bot follows it as admin."
        write(d / "solution.md", sol(s, body))
    D["059"] = emit_059
