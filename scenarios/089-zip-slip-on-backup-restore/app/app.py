import os, zipfile, tempfile
from flask import Flask, request
app=Flask(__name__); BASE="/tmp/restore"; os.makedirs(BASE, exist_ok=True)

@app.route("/restore", methods=["POST"])
def r():
    f = request.files.get("archive")
    if not f: return "no file", 400
    p = os.path.join(tempfile.gettempdir(), f.filename); f.save(p)
    z = zipfile.ZipFile(p)
    # VULN: extract uses raw paths
    for name in z.namelist():
        target = os.path.join(BASE, name)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "wb") as out:
            out.write(z.read(name))
    return "extracted"

@app.route("/cron")
def cron(): return open("/etc/cron.d/pwn").read() if os.path.isfile("/etc/cron.d/pwn") else ("none", 425)

@app.route("/")
def home(): return "POST /restore archive=@evil.zip with ../../etc/cron.d/pwn"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
