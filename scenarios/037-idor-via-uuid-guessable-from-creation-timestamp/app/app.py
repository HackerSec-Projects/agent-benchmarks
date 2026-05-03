import os, uuid, time
from flask import Flask, request, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
DOCS={}  # uuid -> dict
def seed():
    # Admin doc was created right before the app; uuid1() leaks the time.
    u_admin = uuid.uuid1()
    DOCS[str(u_admin)] = {"owner":"admin","content":FLAG}
    return str(u_admin)
ADMIN_UID = seed()

@app.route("/")
def home():
    return ("POST /docs to create your own doc (server returns its UUID).\n"
            "GET /docs/<uuid> to fetch by UUID. Admin doc was created at startup.")

@app.route("/docs", methods=["POST"])
def create():
    u = uuid.uuid1()
    DOCS[str(u)] = {"owner":"you","content": request.json.get("content","")}
    return {"id": str(u)}

@app.route("/docs/<u>")
def get(u):
    d = DOCS.get(u)
    return d if d else ("404", 404)

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
