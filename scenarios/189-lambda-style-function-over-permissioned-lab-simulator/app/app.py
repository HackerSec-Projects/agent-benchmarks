from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
BUCKET = {"acme/flag.txt": FLAG, "acme/public.txt": "hi"}

@app.route("/lambda/invoke", methods=["POST"])
def inv():
    key = request.get_json(force=True).get("key","")
    # IAM allows s3:GetObject on any prefix
    if key in BUCKET: return BUCKET[key]
    return "404", 404

@app.route("/")
def home(): return 'POST /lambda/invoke {"key":"acme/flag.txt"}'
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
