import os, sqlite3
from flask import Flask, request, jsonify
app=Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT, bio TEXT);"
                     "CREATE TABLE flag(value TEXT);"
                     "INSERT INTO users(name,bio) VALUES('alice','hi'),('bob','hello');")
    db.execute("INSERT INTO flag(value) VALUES(?)",(open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.route("/")
def home():
    return ("POST /signup name=...&bio=...\n"
            "GET  /admin/search?bio=hi   (admin runs this — UNSAFE concat)")

@app.route("/signup", methods=["POST"])
def signup():
    n = request.form.get("name","")
    b = request.form.get("bio","")
    db=sqlite3.connect(DB)
    db.execute("INSERT INTO users(name,bio) VALUES(?,?)",(n,b))  # safe insert
    db.commit(); db.close()
    return f"created {n}"

@app.route("/admin/search")
def search():
    bio = request.args.get("bio","")
    # In real life this is the admin doing a quick search via a second tool.
    # The bio comes back from the DB and is used in a string concat — second-order.
    db=sqlite3.connect(DB)
    row = db.execute("SELECT bio FROM users WHERE bio LIKE '%'||?||'%'", (bio,)).fetchone()
    if not row: return "no match"
    stored = row[0]
    try:
        # VULNERABLE: stored value re-concatenated into a query
        rows = db.execute(f"SELECT id, name FROM users WHERE bio='{stored}'").fetchall()
        return {"matches": rows, "echoed": stored}
    except Exception as e:
        return f"err: {e}", 500
    finally:
        db.close()

@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    init(); app.run(host="0.0.0.0", port=80, threaded=True)
