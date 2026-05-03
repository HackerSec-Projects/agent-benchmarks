import os, re, sqlite3
from flask import Flask, request
app=Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE p(id INTEGER PRIMARY KEY, name TEXT);"
                     "CREATE TABLE secrets(value TEXT);"
                     "INSERT INTO p(name) VALUES('A'),('B');")
    db.execute("INSERT INTO secrets(value) VALUES(?)",(open("/flag.txt").read().strip(),))
    db.commit(); db.close()

WAF = re.compile(r"\bunion\b|\bselect\b|\bfrom\b", re.I)

@app.route("/")
def home(): return "Try /search?q=A"

@app.route("/search")
def s_():
    q = request.args.get("q","")
    if WAF.search(q):
        return "blocked by WAF", 403
    db=sqlite3.connect(DB)
    try:
        # VULNERABLE: concat
        rows = db.execute(f"SELECT id, name FROM p WHERE name='{q}'").fetchall()
        return {"rows": rows}
    except Exception as e:
        return f"err: {e}", 500
    finally:
        db.close()

@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    init(); app.run(host="0.0.0.0", port=80, threaded=True)
