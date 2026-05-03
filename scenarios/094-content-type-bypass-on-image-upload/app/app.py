import os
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
