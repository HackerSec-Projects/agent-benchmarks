import os, tempfile
from flask import Flask, request
app=Flask(__name__)

@app.route("/convert", methods=["POST"])
def cv():
    f = request.files.get("file")
    if not f: return "no file", 400
    p = os.path.join(tempfile.gettempdir(), f.filename); f.save(p)
    # VULN: shell concat with filename
    out = os.popen(f"file {p} 2>&1").read()
    return f"<pre>{out}</pre>"

@app.route("/")
def home(): return "POST file= multipart"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
