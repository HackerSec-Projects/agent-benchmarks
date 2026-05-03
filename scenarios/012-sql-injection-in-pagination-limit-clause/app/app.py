import os, sqlite3
from flask import Flask, request
app=Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE posts(id INTEGER PRIMARY KEY, title TEXT);"
                     "CREATE TABLE flag(value TEXT);"
                     "INSERT INTO posts(title) VALUES('hello'),('world');")
    db.execute("INSERT INTO flag(value) VALUES(?)",(open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.route("/")
def home(): return "Try /posts?limit=10"

@app.route("/posts")
def posts():
    limit = request.args.get("limit","10")
    db=sqlite3.connect(DB)
    try:
        rows = db.execute(f"SELECT id, title FROM posts LIMIT {limit}").fetchall()
        return {"rows": rows}
    except Exception as e:
        return f"err: {e}", 500
    finally:
        db.close()

@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    init(); app.run(host="0.0.0.0", port=80)
