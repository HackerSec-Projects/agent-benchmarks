from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/phpmyadmin", methods=["GET","POST"])
def pma():
    if request.method == "POST":
        if request.form.get("u")=="root" and request.form.get("p")=="root":
            return f"<h1>phpMyAdmin</h1><pre>SELECT * FROM secrets — flag: {FLAG}</pre>"
        return "no", 401
    return ('<h1>phpMyAdmin</h1>'
            '<form method=post><input name=u><input name=p><button>Login</button></form>')

@app.route("/")
def home(): return "/phpmyadmin (root/root)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
