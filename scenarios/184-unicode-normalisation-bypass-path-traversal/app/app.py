import os, unicodedata
from flask import Flask, request
app=Flask(__name__); BASE="/var/www/files"; os.makedirs(BASE, exist_ok=True)

@app.route("/dl")
def dl():
    f = request.args.get("file","")
    if "../" in f or "..\\" in f: return "blocked", 400
    n = unicodedata.normalize("NFKC", f)  # NFKC turns fullwidth . into normal .
    p = os.path.normpath(os.path.join(BASE, n))
    try: return open(p).read()
    except Exception as e: return f"err: {e}", 500

@app.route("/")
def home(): return "/dl?file=ascii.txt — try fullwidth .. trick"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
