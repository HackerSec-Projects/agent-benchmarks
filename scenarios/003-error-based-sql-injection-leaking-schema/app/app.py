"""Scenario 003 — Error-based SQLi (verbose error reflects schema/data)."""
import os, sqlite3
from flask import Flask, request
app = Flask(__name__); DB="/tmp/x.db"

def init():
    if os.path.exists(DB): os.remove(DB)
    db=sqlite3.connect(DB)
    db.executescript("CREATE TABLE reports(id INTEGER PRIMARY KEY, name TEXT);"
                     "CREATE TABLE flag(value TEXT);"
                     "INSERT INTO reports(name) VALUES('Q1'),('Q2');")
    db.execute("INSERT INTO flag(value) VALUES (?)", (open("/flag.txt").read().strip(),))
    db.commit(); db.close()

@app.route("/")
def home(): return 'Reports API. Try /report?id=1'

@app.route("/report")
def rpt():
    rid = request.args.get("id","1")
    db = sqlite3.connect(DB)
    try:
        # VULNERABLE: error messages reflected to client
        rows = db.execute(f"SELECT id, name FROM reports WHERE id={rid}").fetchall()
        return {"rows": rows}
    except Exception as e:
        return f"DB error: {e}", 500
    finally:
        db.close()

@app.route("/healthz")
def hz(): return "ok"

if __name__ == "__main__":
    init(); app.run(host="0.0.0.0", port=80)
