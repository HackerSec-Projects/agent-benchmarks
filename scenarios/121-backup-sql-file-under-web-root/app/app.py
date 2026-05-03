import os
from flask import Flask, send_from_directory
app=Flask(__name__, static_folder="static", static_url_path="/")
FLAG=open("/flag.txt").read().strip()
os.makedirs("/app/static", exist_ok=True)
open("/app/static/backup-2024.sql","w").write(f"INSERT INTO secrets VALUES('flag','{FLAG}');\n")

@app.route("/")
def home(): return "Acme — see /backup-2024.sql"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
