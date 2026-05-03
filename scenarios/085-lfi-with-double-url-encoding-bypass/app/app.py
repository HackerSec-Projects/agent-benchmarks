import os, urllib.parse
from flask import Flask, request, send_file, abort
app=Flask(__name__); BASE="/var/www/files"; os.makedirs(BASE, exist_ok=True)
open(BASE+"/q1.txt","w").write("Q1 numbers")

@app.route("/download")
def dl():
    f = request.args.get("file","")
    f = f.replace("../","")  # naive single-pass strip
    p = os.path.join(BASE, f)
    if not os.path.isfile(p): abort(404)
    return send_file(p)

@app.route("/")
def home(): return "/download?file=q1.txt — naive ../ strip; double-encode to bypass."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
