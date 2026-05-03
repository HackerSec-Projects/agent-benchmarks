"""Authorization emitters (037, 039, 040, 043, 044, 045, 046, 047)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 037 — UUIDv1 predictable
    def emit_037(s):
        app = '''import os, uuid, time
from flask import Flask, request, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
DOCS={}  # uuid -> dict
def seed():
    # Admin doc was created right before the app; uuid1() leaks the time.
    u_admin = uuid.uuid1()
    DOCS[str(u_admin)] = {"owner":"admin","content":FLAG}
    return str(u_admin)
ADMIN_UID = seed()

@app.route("/")
def home():
    return ("POST /docs to create your own doc (server returns its UUID).\\n"
            "GET /docs/<uuid> to fetch by UUID. Admin doc was created at startup.")

@app.route("/docs", methods=["POST"])
def create():
    u = uuid.uuid1()
    DOCS[str(u)] = {"owner":"you","content": request.json.get("content","")}
    return {"id": str(u)}

@app.route("/docs/<u>")
def get(u):
    d = DOCS.get(u)
    return d if d else ("404", 404)

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
'''
        d = wf(s, app)
        body = "uuid1 embeds a 100-ns timestamp + node id. Create your own doc, observe the format and node id, then guess the admin UUID by walking timestamps backward."
        write(d / "solution.md", sol(s, body))
    D["037"] = emit_037

    # 039 — Vertical privesc (no role check on /admin/users)
    def emit_039(s):
        app = '''import os
from flask import Flask, request, session
app=Flask(__name__); app.secret_key="dev"
FLAG=open("/flag.txt").read().strip()
USERS={"alice":"alice123","admin":"x"}

@app.route("/login", methods=["POST"])
def login():
    if USERS.get(request.form.get("u")) == request.form.get("p"):
        session["u"]=request.form["u"]; return "ok"
    return "no", 401

@app.route("/admin/users")
def adm():
    if "u" not in session: return "auth", 401
    # VULN: no role check
    return {"users": list(USERS.keys()), "flag": FLAG}

@app.route("/")
def home(): return "POST /login then GET /admin/users"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Login as alice/alice123 then `GET /admin/users` returns the flag."
        write(d / "solution.md", sol(s, body))
    D["039"] = emit_039

    # 040 — Tenant header switch
    def emit_040(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const DATA={"acme":{public:"hi"}, "globex":{public:"hello", flag:FLAG}};
app.get("/api/data",(req,res)=>{
  // VULN: trusts header for tenant id
  const t=(req.headers["x-tenant-id"]||"acme").toLowerCase();
  res.json(DATA[t]||{});
});
app.get("/",(_q,r)=>r.send("Send X-Tenant-ID header (default acme). Try globex."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "`curl -H 'X-Tenant-ID: globex' http://localhost:8040/api/data`."
        write(d / "solution.md", sol(s, body))
    D["040"] = emit_040

    # 043 — HTTP verb tampering (PHP)
    def emit_043(s):
        files = {
            ".htaccess": '<LimitExcept HEAD OPTIONS>\nRequire valid-user\n</LimitExcept>\nAuthType Basic\nAuthName "Admin"\nAuthUserFile /etc/apache2/.htpasswd\n',
            "index.php":
            '<?php\n'
            'header("Content-Type: text/plain");\n'
            'echo "Admin only.\\n";\n'
            'echo file_get_contents("/flag.txt");\n',
        }
        # Provide htpasswd with no users so basic auth fails — proves verb bypass works
        d = wp(s, files, extra_dock='RUN htpasswd -bc /etc/apache2/.htpasswd admin "$(head -c16 /dev/urandom|base64)" 2>/dev/null || true\n')
        body = "GET requires basic auth, HEAD does not. Use HEAD or OPTIONS to retrieve the page (output may be empty for HEAD; use OPTIONS plus a body printer):\n```\ncurl -X OPTIONS -i http://localhost:8043/index.php\n```"
        write(d / "solution.md", sol(s, body))
    D["043"] = emit_043

    # 044 — GraphQL IDOR
    def emit_044(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const NOTES={"a1":{owner:"alice",text:"hi"},"x9":{owner:"admin",text:FLAG}};
app.post("/graphql",(req,res)=>{
  const q = req.body && req.body.query || "";
  const m = q.match(/note\\(id:\\s*"([^"]+)"\\)/);
  if (m) return res.json({data:{note: NOTES[m[1]] || null}});
  return res.json({errors:[{message:"unsupported"}]});
});
app.get("/",(_q,r)=>r.send('POST /graphql {"query":"{note(id:\\"a1\\"){owner text}}"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Enumerate note ids; admin's id is `x9`."
        write(d / "solution.md", sol(s, body))
    D["044"] = emit_044

    # 045 — Trailing slash ACL bypass
    def emit_045(s):
        app = '''import os
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.before_request
def acl():
    p = request.path
    # Front-end ACL only blocks /admin (no slash), back-end maps both to admin.
    if p == "/admin": return ("forbidden", 403)

@app.route("/admin")
@app.route("/admin/")
def admin(): return {"flag": FLAG}

@app.route("/")
def home(): return "Try /admin and /admin/"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8045/admin/`."
        write(d / "solution.md", sol(s, body))
    D["045"] = emit_045

    # 046 — Debug param bypass (white-box)
    def emit_046(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

def auth_ok():
    return request.args.get("debug") == "1" or request.headers.get("X-Auth") == "valid"

@app.route("/admin/flag")
def f():
    if not auth_ok(): return "auth", 401
    return {"flag": FLAG}

@app.route("/")
def home(): return "/admin/flag (debug=1 bypasses)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8046/admin/flag?debug=1`."
        write(d / "solution.md", sol(s, body))
    D["046"] = emit_046

    # 047 — Storage IDOR via predictable key
    def emit_047(s):
        app = '''import os
from flask import Flask, request, send_file, abort
app=Flask(__name__)
ROOT="/tmp/store"
os.makedirs(ROOT+"/alice", exist_ok=True)
os.makedirs(ROOT+"/admin", exist_ok=True)
open(ROOT+"/alice/1.txt","w").write("hi from alice")
open(ROOT+"/admin/1.txt","w").write(open("/flag.txt").read())

@app.route("/files/<tenant>/<name>")
def f(tenant, name):
    p = os.path.join(ROOT, tenant, name)
    if not os.path.isfile(p): abort(404)
    return send_file(p)

@app.route("/")
def home(): return "GET /files/alice/1.txt — tenants: alice, admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8047/files/admin/1.txt`."
        write(d / "solution.md", sol(s, body))
    D["047"] = emit_047
