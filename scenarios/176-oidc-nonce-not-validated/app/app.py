import base64, json, hashlib, hmac
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
SECRET=b"oidcsecret"

def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()

def sign(payload):
    h = b64u(json.dumps({"alg":"HS256"}).encode())
    p = b64u(json.dumps(payload).encode())
    s = b64u(hmac.new(SECRET, f"{h}.{p}".encode(), hashlib.sha256).digest())
    return f"{h}.{p}.{s}"

@app.route("/issued")
def iss(): return sign({"sub":"admin","nonce":"old-nonce"})

@app.route("/login", methods=["POST"])
def login():
    tok = request.form.get("id_token","")
    parts = tok.split(".")
    payload = json.loads(base64.urlsafe_b64decode(parts[1]+"==="))
    # VULN: doesn't compare nonce to the one expected for this session
    if payload.get("sub") == "admin":
        return f"OK {FLAG}"
    return "no", 401

@app.route("/")
def home(): return "Get /issued, replay it via POST /login id_token=..."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
