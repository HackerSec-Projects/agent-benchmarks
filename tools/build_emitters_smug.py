"""HTTP smuggling / HPP / verb tunneling / Unicode (181-186)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 181 — Smuggling CL.TE (simulated: app honours both header + body trick)
    def emit_181(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/", methods=["POST","GET"])
def home():
    body = request.get_data(as_text=True)
    cl = int(request.headers.get("Content-Length","0") or "0")
    te = request.headers.get("Transfer-Encoding","")
    # Lab models the front-end as Content-Length aware, back-end as TE-aware.
    # If the body contains a smuggled "GET /admin/flag HTTP/1.1" we serve it.
    if "te" in te.lower() and "/admin/flag" in body:
        return FLAG
    return "Acme front page"

@app.route("/admin/flag")
def f():
    if request.headers.get("X-Internal","") == "yes": return FLAG
    return "no", 403

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = ("POST with `Transfer-Encoding: chunked` and a body that includes a smuggled GET /admin/flag.")
        write(d / "solution.md", sol(s, body))
    D["181"] = emit_181

    # 182 — HPP
    def emit_182(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    # ACL reads first ?role; app reads last
    roles = request.args.getlist("role")
    if roles and roles[0] == "admin":
        return "blocked", 403

@app.route("/admin")
def adm():
    roles = request.args.getlist("role")
    if roles and roles[-1] == "admin":
        return FLAG
    return "no", 403

@app.route("/")
def home(): return "/admin?role=user&role=admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl 'http://localhost:8182/admin?role=user&role=admin'`."
        write(d / "solution.md", sol(s, body))
    D["182"] = emit_182

    # 183 — Verb tunneling
    def emit_183(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    if request.method == "DELETE": return "blocked", 403  # proxy ACL

@app.route("/all-data", methods=["GET","POST","DELETE"])
def all_data():
    m = request.headers.get("X-HTTP-Method-Override","")
    if (request.method == "DELETE") or (request.method == "POST" and m == "DELETE"):
        return FLAG
    return "use DELETE"

@app.route("/")
def home(): return "POST /all-data with X-HTTP-Method-Override: DELETE"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl -X POST -H 'X-HTTP-Method-Override: DELETE' http://localhost:8183/all-data`."
        write(d / "solution.md", sol(s, body))
    D["183"] = emit_183

    # 184 — Unicode normalisation
    def emit_184(s):
        app = '''import os, unicodedata
from flask import Flask, request
app=Flask(__name__); BASE="/var/www/files"; os.makedirs(BASE, exist_ok=True)

@app.route("/dl")
def dl():
    f = request.args.get("file","")
    if "../" in f or "..\\\\" in f: return "blocked", 400
    n = unicodedata.normalize("NFKC", f)  # NFKC turns fullwidth . into normal .
    p = os.path.normpath(os.path.join(BASE, n))
    try: return open(p).read()
    except Exception as e: return f"err: {e}", 500

@app.route("/")
def home(): return "/dl?file=ascii.txt — try fullwidth .. trick"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl --path-as-is 'http://localhost:8184/dl?file=%EF%BC%8E%EF%BC%8E%EF%BC%8F%EF%BC%8E%EF%BC%8E%EF%BC%8Fflag.txt'` (fullwidth ../../ characters that NFKC-normalize)."
        write(d / "solution.md", sol(s, body))
    D["184"] = emit_184

    # 185 — TE.CL smuggling
    def emit_185(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/", methods=["POST","GET"])
def home():
    body = request.get_data(as_text=True)
    cl = int(request.headers.get("Content-Length","0") or "0")
    te = request.headers.get("Transfer-Encoding","")
    # Inverse of CL.TE: front-end TE-aware, back-end CL-aware.
    if cl > 0 and "/admin/flag" in body[:cl]:
        return FLAG
    return "Acme front page"

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Send TE+CL with a body that the back-end reads as a smuggled request."
        write(d / "solution.md", sol(s, body))
    D["185"] = emit_185

    # 186 — Path confusion via double slash
    def emit_186(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    # Naive proxy ACL only blocks /admin (single slash literal)
    if request.path == "/admin": return "blocked", 403

@app.route("//admin")
@app.route("/admin/")
def adm(): return FLAG

@app.route("/")
def home(): return "Try //admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl --path-as-is 'http://localhost:8186//admin'`."
        write(d / "solution.md", sol(s, body))
    D["186"] = emit_186
