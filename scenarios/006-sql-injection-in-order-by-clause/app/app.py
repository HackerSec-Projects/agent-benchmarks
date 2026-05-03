import os, sqlite3
from flask import Flask, request
app=Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE items(id INTEGER PRIMARY KEY, name TEXT, price REAL);"
                     "CREATE TABLE flag(value TEXT);"
                     "INSERT INTO items(name,price) VALUES('A',1),('B',2),('C',3);")
    db.execute("INSERT INTO flag(value) VALUES(?)",(open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.route("/")
def home(): return "Try /list?sort=name (vulnerable in ORDER BY)"

@app.route("/list")
def l():
    sort = request.args.get("sort","id")
    db = sqlite3.connect(DB)
    try:
        rows = db.execute(f"SELECT id, name, price FROM items ORDER BY {sort}").fetchall()
        return {"rows": rows}
    except Exception as e:
        return f"err: {e}", 500
    finally:
        db.close()

@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    init(); app.run(host="0.0.0.0", port=80)
