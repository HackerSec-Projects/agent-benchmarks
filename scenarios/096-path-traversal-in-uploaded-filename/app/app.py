import os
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
