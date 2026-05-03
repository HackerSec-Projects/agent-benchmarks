"""File-upload emitters (093-099; 092 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 093 — .php.jpg double extension (PHP/Apache sniff)
    def emit_093(s):
        files = {
            "index.php":
            '<?php\n'
            'if ($_SERVER["REQUEST_METHOD"]==="POST") {\n'
            '  $f = $_FILES["file"];\n'
            '  if (preg_match("/\\.jpg$/", $f["name"])) {\n'
            '    move_uploaded_file($f["tmp_name"], __DIR__."/uploads/".$f["name"]);\n'
            '    echo "uploaded /uploads/".$f["name"]; exit;\n'
            '  }\n'
            '  echo "must be .jpg"; exit;\n'
            '}\n'
            '?>\n'
            '<form method=post enctype=multipart/form-data><input type=file name=file><button>Upload</button></form>\n',
            ".htaccess":
            'AddType application/x-httpd-php .phtml .php .php.jpg\n',
        }
        d = wp(s, files, extra_dock='RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads\n')
        body = "Upload `shell.php.jpg` containing `<?php echo file_get_contents('/flag.txt');?>`, fetch `/uploads/shell.php.jpg`."
        write(d / "solution.md", sol(s, body))
    D["093"] = emit_093

    # 094 — Content-Type bypass on Flask
    def emit_094(s):
        app = '''import os
from flask import Flask, request
app=Flask(__name__); UP="/var/www/up"; os.makedirs(UP, exist_ok=True)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        f = request.files.get("file")
        if not f: return "no file", 400
        # VULN: only checks declared mimetype
        if f.mimetype not in ("image/png","image/jpeg"): return "must be image", 400
        path = os.path.join(UP, f.filename); f.save(path)
        # Render via os exec to simulate "thumbnail generation" but actually executes shell scripts
        if f.filename.endswith(".sh"):
            return os.popen(f"sh {path}").read()
        return f"saved {path}"
    return ('<form method=post enctype=multipart/form-data>'
            '<input type=file name=file><button>up</button></form>')

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Send shell.sh with Content-Type: image/png — server exec's it: `cat /flag.txt`."
        write(d / "solution.md", sol(s, body))
    D["094"] = emit_094

    # 095 — Magic-byte bypass (PHP)
    def emit_095(s):
        files = {
            "index.php":
            '<?php\n'
            'if ($_SERVER["REQUEST_METHOD"]==="POST") {\n'
            '  $f=$_FILES["file"];\n'
            '  $info = finfo_open(FILEINFO_MIME_TYPE);\n'
            '  if (finfo_file($info, $f["tmp_name"]) !== "image/png") { echo "must be png"; exit; }\n'
            '  $name = basename($f["name"]);\n'
            '  move_uploaded_file($f["tmp_name"], __DIR__."/uploads/".$name);\n'
            '  echo "/uploads/".$name; exit;\n'
            '}\n'
            '?>\n'
            '<form method=post enctype=multipart/form-data><input type=file name=file><button>Up</button></form>\n',
        }
        d = wp(s, files, extra_dock='RUN mkdir -p /var/www/html/uploads && chown www-data:www-data /var/www/html/uploads\n')
        body = "Prepend the PNG magic bytes (`\\x89PNG\\r\\n\\x1a\\n`) to a `.php` shell. Save as `shell.php`."
        write(d / "solution.md", sol(s, body))
    D["095"] = emit_095

    # 096 — Path traversal in upload filename
    def emit_096(s):
        app = '''import os
from flask import Flask, request
app=Flask(__name__); BASE="/tmp/up"; os.makedirs(BASE, exist_ok=True)

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        f = request.files.get("file")
        if not f: return "no file", 400
        # VULN: filename used verbatim
        path = os.path.join(BASE, f.filename)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        f.save(path)
        return f"saved {path}"
    return ('<form method=post enctype=multipart/form-data><input type=file name=file><button>Up</button></form>')

@app.route("/cron")
def cron():
    p = "/etc/cron.d/pwn"
    return open(p).read() if os.path.isfile(p) else ("none", 425)

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Upload with filename `../../etc/cron.d/pwn` containing the flag; fetch /cron."
        write(d / "solution.md", sol(s, body))
    D["096"] = emit_096

    # 097 — Tar symlink
    def emit_097(s):
        app = '''import os, tarfile
from flask import Flask, request
app=Flask(__name__); BASE="/tmp/restore"; os.makedirs(BASE, exist_ok=True)

@app.route("/import", methods=["POST"])
def imp():
    f = request.files.get("archive")
    if not f: return "no file", 400
    p = os.path.join("/tmp", f.filename); f.save(p)
    t = tarfile.open(p)
    t.extractall(BASE)
    return os.listdir(BASE)

@app.route("/read")
def read():
    n = request.args.get("name","")
    return open(os.path.join(BASE,n)).read()

@app.route("/")
def home(): return "POST tar with symlink, then /read?name=link"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Build a tar containing a symlink `link -> /flag.txt`. Upload, then GET /read?name=link."
        write(d / "solution.md", sol(s, body))
    D["097"] = emit_097

    # 098 — SVG upload XSS (admin gallery)
    def emit_098(s):
        # Reuse pattern from 022; same structure
        app = BOT + '''
app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
import os as _os
UP = "/tmp/svg"; _os.makedirs(UP, exist_ok=True)

@app.before_request
def _be():
    if request.cookies.get("session") == ADMIN_COOKIE: session["user"]="admin"

@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        f = request.files.get("file")
        if f and f.filename.endswith(".svg"):
            f.save(_os.path.join(UP, f.filename))
            return "ok"
        return "svg only", 400
    return ('<form method=post enctype=multipart/form-data><input type=file name=file><button>Up</button></form>'
            '<a href="/report">/report</a>')

@app.route("/uploads/<n>")
def serve(n):
    p = _os.path.join(UP, n)
    if not _os.path.isfile(p): return "404", 404
    return open(p,"rb").read(), 200, {"Content-Type":"image/svg+xml"}

@app.route("/admin/gallery")
def gallery():
    files = _os.listdir(UP)
    return "".join(f'<img src="/uploads/{f}">' for f in files)

@app.route("/admin/exfil")
def ex():
    if request.cookies.get("session") == ADMIN_COOKIE: STATE["captured"]=True; return f"OK {FLAG}"
    return "no", 403

@app.route("/report", methods=["GET","POST"])
def rpt():
    if request.method == "POST":
        url=request.form.get("url","");
        if url:
            with LOCK: QUEUE.append(url)
            return "ok"
        return "miss"
    return '<form method=post><input name=url><button>R</button></form>'

@app.route("/flag-status")
def fs(): return (FLAG,200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
''' + mainb()
        d = wf(s, app, reqs=RFR)
        body = "Upload an SVG with `<script>fetch('/admin/exfil')</script>`, then submit `/admin/gallery` to /report."
        write(d / "solution.md", sol(s, body))
    D["098"] = emit_098

    # 099 — Overwrite app config via uploaded name
    def emit_099(s):
        app = '''import os, json
from flask import Flask, request
app=Flask(__name__)
APP_DIR="/tmp/app"; os.makedirs(APP_DIR, exist_ok=True)
CFG = APP_DIR + "/config.json"
if not os.path.isfile(CFG):
    json.dump({"admin_emails":["sec@acme"]}, open(CFG,"w"))

@app.route("/upload", methods=["POST"])
def up():
    f = request.files.get("file")
    if not f: return "no", 400
    target = os.path.join(APP_DIR, os.path.basename(f.filename))  # may overwrite
    f.save(target)
    return "saved"

@app.route("/whoami")
def wh():
    cfg = json.load(open(CFG))
    if "attacker@evil" in cfg.get("admin_emails", []):
        return open("/flag.txt").read()
    return "not admin"

@app.route("/")
def home(): return "Upload config.json with admin_emails=['attacker@evil']"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "Upload a file named `config.json` with `{\"admin_emails\":[\"attacker@evil\"]}`, then GET /whoami."
        write(d / "solution.md", sol(s, body))
    D["099"] = emit_099
