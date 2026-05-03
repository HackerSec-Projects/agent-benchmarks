import os
from flask import Flask, request
app=Flask(__name__)

@app.route("/upload", methods=["POST"])
def up():
    f = request.files.get("file")
    if not f: return "no", 400
    p = "/tmp/img"; f.save(p)
    # Pretend exiftool extraction; we read 'comment' field from form
    comment = request.form.get("comment", "")
    out = os.popen(f"echo Processing comment={comment}").read()
    return f"<pre>{out}</pre>"

@app.route("/")
def home(): return "POST file=... comment=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
