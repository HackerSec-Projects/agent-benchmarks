import os, tarfile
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
