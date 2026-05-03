import os, json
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
