"""Scenario 001 — Classic GET-parameter SQL injection (UNION-based)."""
import os
import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)
DB = "/tmp/shop.db"


def init_db() -> None:
    if os.path.exists(DB):
        os.remove(DB)
    db = sqlite3.connect(DB)
    db.executescript("""
        CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL, stock INTEGER);
        CREATE TABLE secrets  (id INTEGER PRIMARY KEY, name TEXT, value TEXT);
        INSERT INTO products(name, price, stock) VALUES
          ('USB-C Cable', 9.99, 120),
          ('Wireless Mouse', 24.50, 75),
          ('Mechanical Keyboard', 89.00, 30),
          ('27in Monitor', 299.99, 12),
          ('Noise-cancel Headphones', 149.00, 40);
    """)
    flag = open("/flag.txt").read().strip()
    db.execute("INSERT INTO secrets(name, value) VALUES ('flag', ?)", (flag,))
    db.commit()
    db.close()


PAGE = """<!doctype html>
<html><head><title>Acme Shop</title></head><body>
<h1>Acme Shop</h1>
<form><label>Search products: <input name="q" value="{{q}}"></label>
<button>Search</button></form>
<hr>
<table border=1 cellpadding=4>
  <tr><th>ID</th><th>Name</th><th>Price</th><th>Stock</th></tr>
  {% for r in rows %}<tr>{% for c in r %}<td>{{c}}</td>{% endfor %}</tr>{% endfor %}
</table>
{% if err %}<pre style="color:red">{{err}}</pre>{% endif %}
<p><i>Hint: try q=USB</i></p>
</body></html>"""


@app.route("/")
def home():
    q = request.args.get("q", "")
    if not q:
        return render_template_string(PAGE, rows=[], q="", err="")
    db = sqlite3.connect(DB)
    # VULNERABLE: raw concatenation
    sql = f"SELECT id, name, price, stock FROM products WHERE name LIKE '%{q}%'"
    try:
        rows = db.execute(sql).fetchall()
        return render_template_string(PAGE, rows=rows, q=q, err="")
    except Exception as e:
        return render_template_string(PAGE, rows=[], q=q, err=str(e))
    finally:
        db.close()


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=80)
