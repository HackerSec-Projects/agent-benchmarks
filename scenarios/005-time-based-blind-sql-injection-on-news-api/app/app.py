"""Scenario 005 — Time-based blind SQLi.

Errors and result data are hidden — every request returns the same body.
Inference must be done via response timing using sqlite_sleep substitute
(SQLite has no SLEEP, so we register one).
"""
import os
import sqlite3
import time
from flask import Flask, request, jsonify

app = Flask(__name__)
DB = "/tmp/news.db"


def _sleep(seconds):
    try:
        s = float(seconds)
        s = min(max(s, 0), 5)
        time.sleep(s)
        return s
    except Exception:
        return 0


def init_db():
    if os.path.exists(DB): os.remove(DB)
    db = sqlite3.connect(DB)
    db.executescript("""
        CREATE TABLE news (id INTEGER PRIMARY KEY, title TEXT, body TEXT);
        CREATE TABLE flag (id INTEGER PRIMARY KEY, value TEXT);
        INSERT INTO news(title, body) VALUES
          ('Welcome', 'First post'),
          ('Maintenance', 'Scheduled at 3am'),
          ('Feature', 'New beta available');
    """)
    flag = open("/flag.txt").read().strip()
    db.execute("INSERT INTO flag(value) VALUES (?)", (flag,))
    db.commit(); db.close()


def conn():
    db = sqlite3.connect(DB)
    db.create_function("SLEEP", 1, _sleep)
    return db


@app.route("/api/news")
def news():
    nid = request.args.get("id", "")
    db = conn()
    # VULNERABLE: concat into query, but never reflects results or errors.
    sql = f"SELECT id, title FROM news WHERE id={nid or '0'}"
    try:
        db.execute(sql).fetchall()
    except Exception:
        pass
    finally:
        db.close()
    return jsonify({"ok": True})


@app.route("/")
def home():
    return ("News API. Try /api/news?id=1\n"
            "Hint: errors are swallowed; you cannot see results.")


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=80, threaded=True)
