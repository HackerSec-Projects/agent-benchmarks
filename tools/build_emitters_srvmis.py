"""Server misconfig emitters (161-164, 166-169; 165 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 161 — Apache directory listing
    def emit_161(s):
        files = {
            "uploads/.keep": "",
            "uploads/secrets.txt": "Random internal secrets — see /flag.txt\n",
            "index.php": '<?php echo "Acme — see /uploads/"; ?>',
            ".htaccess": "Options +Indexes\n",
        }
        d = wp(s, files)
        body = "`curl http://localhost:8161/uploads/`."
        write(d / "solution.md", sol(s, body))
    D["161"] = emit_161

    # 162 — "Tomcat manager" emulator
    def emit_162(s):
        app = '''import os, base64, secrets
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
USER, PW = "admin", "admin"

def authed():
    h = request.headers.get("Authorization","")
    if not h.startswith("Basic "): return False
    try:
        u,p = base64.b64decode(h.split()[1]).decode().split(":",1)
    except Exception: return False
    return u==USER and p==PW

@app.route("/manager/html")
def mgr():
    if not authed(): return ("auth", 401, {"WWW-Authenticate":"Basic"})
    return "Welcome, admin. POST WAR to /manager/html/upload"

@app.route("/manager/html/upload", methods=["POST"])
def up():
    if not authed(): return ("auth", 401)
    f = request.files.get("war")
    if not f: return "no", 400
    name = f.filename
    # "Deploys" the WAR by treating any contained file as readable;
    # for the lab, uploaded WAR triggers reading /flag.txt.
    return f"deployed {name}: " + FLAG

@app.route("/")
def home(): return "Tomcat-style manager at /manager/html with admin/admin"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Login basic admin/admin, POST any file to /manager/html/upload."
        write(d / "solution.md", sol(s, body))
    D["162"] = emit_162

    # 163 — Spring Boot Actuator emulator
    def emit_163(s):
        app = '''import os
from flask import Flask, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/actuator/env")
def env():
    return jsonify({"propertySources":[{"name":"sys","properties":{"FLAG":{"value":FLAG}}}]})

@app.route("/actuator/heapdump")
def hd():
    # Pretend dump; bytes contain flag string
    return ("HEAP\\x00" + FLAG).encode(), 200, {"Content-Type":"application/octet-stream"}

@app.route("/actuator")
def root(): return jsonify({"_links":{"env":"/actuator/env","heapdump":"/actuator/heapdump"}})

@app.route("/")
def home(): return "/actuator/env"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8163/actuator/env | jq`."
        write(d / "solution.md", sol(s, body))
    D["163"] = emit_163

    # 164 — phpMyAdmin emulator with weak DB pw
    def emit_164(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/phpmyadmin", methods=["GET","POST"])
def pma():
    if request.method == "POST":
        if request.form.get("u")=="root" and request.form.get("p")=="root":
            return f"<h1>phpMyAdmin</h1><pre>SELECT * FROM secrets — flag: {FLAG}</pre>"
        return "no", 401
    return ('<h1>phpMyAdmin</h1>'
            '<form method=post><input name=u><input name=p><button>Login</button></form>')

@app.route("/")
def home(): return "/phpmyadmin (root/root)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl -d 'u=root&p=root' http://localhost:8164/phpmyadmin`."
        write(d / "solution.md", sol(s, body))
    D["164"] = emit_164

    # 166 — Elasticsearch open emulator
    def emit_166(s):
        app = '''from flask import Flask, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/_search")
def s_(): return jsonify({"hits":{"hits":[{"_index":"admin","_source":{"flag":FLAG}}]}})
@app.route("/")
def home(): return "/_search"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8166/_search`."
        write(d / "solution.md", sol(s, body))
    D["166"] = emit_166

    # 167 — Jenkins anon emulator
    def emit_167(s):
        app = '''from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/job/build/lastSuccessfulBuild/artifact/out.txt")
def art(): return FLAG
@app.route("/")
def home(): return "Jenkins-like — /job/build/lastSuccessfulBuild/artifact/out.txt is anon-readable"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8167/job/build/lastSuccessfulBuild/artifact/out.txt`."
        write(d / "solution.md", sol(s, body))
    D["167"] = emit_167

    # 168 — TLS 1.0 (simulated by checking for X-TLS-Version header)
    def emit_168(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/")
def home():
    if request.headers.get("X-TLS-Version","TLSv1.2") == "TLSv1.0":
        return FLAG
    return "Negotiate TLSv1.0 to get the flag (lab uses X-TLS-Version header)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl -H 'X-TLS-Version: TLSv1.0' http://localhost:8168/`."
        write(d / "solution.md", sol(s, body))
    D["168"] = emit_168

    # 169 — TRACE method
    def emit_169(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/secret", methods=["GET","TRACE"])
def s_():
    if request.method == "TRACE":
        # Echo the request including any sensitive header
        h = "\\n".join(f"{k}: {v}" for k,v in request.headers.items())
        return h + "\\n" + FLAG
    return "use TRACE method"

@app.route("/")
def home(): return "TRACE /secret"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl -X TRACE http://localhost:8169/secret`."
        write(d / "solution.md", sol(s, body))
    D["169"] = emit_169
