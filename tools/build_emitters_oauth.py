"""OAuth/SSO emitters (174-177)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 174 — OAuth state not validated
    def emit_174(s):
        app = BOT + '''
app = Flask(__name__)

@app.route("/oauth/cb")
def cb():
    # No state validation
    code = request.args.get("code","")
    if request.cookies.get("session") == ADMIN_COOKIE and code == "attacker-bound":
        STATE["captured"] = True
    return "cb"

@app.route("/report", methods=["GET","POST"])
def rpt():
    if request.method == "POST":
        u = request.form.get("url","");
        if u: QUEUE.append(u); return "ok"
        return "miss"
    return '<form method=post><input name=url></form>'

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/")
def home(): return "Submit /oauth/cb?code=attacker-bound to /report"
@app.route("/healthz")
def hz(): return "ok"
''' + mainb()
        d = wf(s, app, reqs=RFR)
        body = "Submit `http://127.0.0.1:80/oauth/cb?code=attacker-bound` to /report."
        write(d / "solution.md", sol(s, body))
    D["174"] = emit_174

    # 175 — SAML XSW (white-box, simplified)
    def emit_175(s):
        app = '''import re
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/saml/acs", methods=["POST"])
def acs():
    body = request.get_data(as_text=True)
    # VULN: signature ID is matched first, but we read NameID from ANY assertion.
    name = ""
    if "<SignedAssertion" in body and "Signature" in body:
        m = re.search(r"<NameID>([^<]+)</NameID>", body)
        if m: name = m.group(1)
    if name == "admin":
        return f"Welcome admin — {FLAG}"
    return "user " + name

@app.route("/")
def home(): return "POST SAML body to /saml/acs"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "POST `<SignedAssertion>...</SignedAssertion><Signature/><Assertion><NameID>admin</NameID></Assertion>`"
        write(d / "solution.md", sol(s, body))
    D["175"] = emit_175

    # 176 — OIDC nonce not validated
    def emit_176(s):
        app = '''import base64, json, hashlib, hmac
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
SECRET=b"oidcsecret"

def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()

def sign(payload):
    h = b64u(json.dumps({"alg":"HS256"}).encode())
    p = b64u(json.dumps(payload).encode())
    s = b64u(hmac.new(SECRET, f"{h}.{p}".encode(), hashlib.sha256).digest())
    return f"{h}.{p}.{s}"

@app.route("/issued")
def iss(): return sign({"sub":"admin","nonce":"old-nonce"})

@app.route("/login", methods=["POST"])
def login():
    tok = request.form.get("id_token","")
    parts = tok.split(".")
    payload = json.loads(base64.urlsafe_b64decode(parts[1]+"==="))
    # VULN: doesn't compare nonce to the one expected for this session
    if payload.get("sub") == "admin":
        return f"OK {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "Get /issued, replay it via POST /login id_token=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Get token from /issued, POST it to /login."
        write(d / "solution.md", sol(s, body))
    D["176"] = emit_176

    # 177 — OAuth code reuse
    def emit_177(s):
        app = '''import time
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
CODE = "leaked-code-123"
USED_AT = {"v": 0}

@app.route("/oauth/token", methods=["POST"])
def tok():
    code = request.form.get("code","")
    if code != CODE: return "bad", 400
    # VULN: doesn't invalidate, allows reuse for 60s
    USED_AT["v"] = time.time()
    return f"access_token=1234 flag={FLAG}"

@app.route("/")
def home(): return "POST /oauth/token code=leaked-code-123 (works repeatedly)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Replay POST with the leaked code multiple times."
        write(d / "solution.md", sol(s, body))
    D["177"] = emit_177
