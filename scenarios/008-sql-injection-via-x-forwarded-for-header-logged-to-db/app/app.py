import os, sqlite3
from flask import Flask, request
app=Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE audit(id INTEGER PRIMARY KEY, ip TEXT);"
                     "CREATE TABLE flag(value TEXT);")
    db.execute("INSERT INTO flag(value) VALUES(?)",(open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.before_request
def log():
    ip = request.headers.get("X-Forwarded-For","-")
    db=sqlite3.connect(DB)
    try:
        # VULNERABLE: header concatenated raw
        db.execute(f"INSERT INTO audit(ip) VALUES('{ip}')")
        db.commit()
    except Exception:
        pass
    db.close()

@app.route("/")
def home(): return "Acme app — admin audit at /admin/audit"

@app.route("/admin/audit")
def audit():
    db=sqlite3.connect(DB)
    rows = db.execute("SELECT ip FROM audit ORDER BY id DESC LIMIT 5").fetchall()
    db.close()
    return {"recent": rows}

@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    init(); app.run(host="0.0.0.0", port=80, threaded=True)
