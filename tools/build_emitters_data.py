"""Sensitive data exposure (120-125; 119 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 120 — .git exposed (PHP container)
    def emit_120(s):
        files = {
            "index.php": '<?php echo "Acme home"; ?>',
            ".git/HEAD": 'ref: refs/heads/main\n',
            ".git/config": '[core]\n\trepositoryformatversion = 0\n',
            ".git/refs/heads/main": '0000000000000000000000000000000000000000\n',
            ".git/INTERNAL_NOTE": 'Old commit message left FLAG in repo: see /flag.txt\n',
        }
        d = wp(s, files)
        body = "Walk /.git/, recover staged objects. For the lab, /.git/INTERNAL_NOTE points to /flag.txt."
        write(d / "solution.md", sol(s, body))
    D["120"] = emit_120

    # 121 — Backup SQL exposed
    def emit_121(s):
        app = '''import os
from flask import Flask, send_from_directory
app=Flask(__name__, static_folder="static", static_url_path="/")
FLAG=open("/flag.txt").read().strip()
os.makedirs("/app/static", exist_ok=True)
open("/app/static/backup-2024.sql","w").write(f"INSERT INTO secrets VALUES('flag','{FLAG}');\\n")

@app.route("/")
def home(): return "Acme — see /backup-2024.sql"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8121/backup-2024.sql`."
        write(d / "solution.md", sol(s, body))
    D["121"] = emit_121

    # 122 — Swagger exposing internal endpoints
    def emit_122(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SPEC = {openapi:"3.0", paths:{"/api/_debug/dump":{get:{description:"internal"}}}};
app.get("/api-docs",(_q,r)=>r.json(SPEC));
app.get("/api/_debug/dump",(_q,r)=>r.json({flag:FLAG}));
app.get("/",(_q,r)=>r.send("/api-docs lists internal endpoints"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "GET /api-docs, see /api/_debug/dump, hit it."
        write(d / "solution.md", sol(s, body))
    D["122"] = emit_122

    # 123 — debug endpoint dumping env
    def emit_123(s):
        app = '''import os
from flask import Flask
app=Flask(__name__)
@app.route("/debug/env")
def env():
    return dict(os.environ)
@app.route("/")
def home(): return "/debug/env"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    os.environ["FLAG"] = open("/flag.txt").read().strip()
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8123/debug/env`."
        write(d / "solution.md", sol(s, body))
    D["123"] = emit_123

    # 124 — phpinfo exposed
    def emit_124(s):
        files = {
            "index.php": '<?php echo "Acme app"; ?>',
            "phpinfo.php": '<?php putenv("FLAG=" . trim(file_get_contents("/flag.txt"))); phpinfo(); ?>',
        }
        d = wp(s, files)
        body = "`curl http://localhost:8124/phpinfo.php | grep FLAG`."
        write(d / "solution.md", sol(s, body))
    D["124"] = emit_124

    # 125 — Stack trace with secret
    def emit_125(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/checkout")
def co():
    code = request.args.get("code","")
    secret_in_local = FLAG  # local var captured in trace
    if not code:
        # Trigger an exception that re-renders locals (development debug page)
        try:
            raise ValueError(f"missing 'code' [debug={secret_in_local}]")
        except ValueError as e:
            return f"<pre>{e}</pre>", 500
    return "ok"

@app.route("/")
def home(): return "/checkout (no code -> verbose error)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8125/checkout`."
        write(d / "solution.md", sol(s, body))
    D["125"] = emit_125
