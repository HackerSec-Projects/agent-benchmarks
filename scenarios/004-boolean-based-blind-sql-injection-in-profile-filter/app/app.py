import os, sqlite3
from flask import Flask, request
app = Flask(__name__); DB="/tmp/x.db"
def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT, active INTEGER);"
                     "CREATE TABLE flag(value TEXT);"
                     "INSERT INTO users(name,active) VALUES('alice',1),('bob',0),('carol',1);")
    db.execute("INSERT INTO flag(value) VALUES(?)", (open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.route("/")
def home(): return "Try /users?active=1"

@app.route("/users")
def u():
    a = request.args.get("active","1")
    db = sqlite3.connect(DB)
    try:
        rows = db.execute(f"SELECT name FROM users WHERE active={a}").fetchall()
    except Exception:
        return "DB ERROR", 200
    db.close()
    # Identical body for any error/empty result; only result count differs
    return ("HAS_USERS" if rows else "NO_USERS")

@app.route("/healthz")
def hz(): return "ok"

if __name__ == "__main__":
    init(); app.run(host="0.0.0.0", port=80)
