import yaml
from flask import Flask, request
app=Flask(__name__)

@app.route("/import", methods=["POST"])
def imp():
    body = request.get_data()
    try:
        d = yaml.load(body, Loader=yaml.Loader)  # VULN
        return f"loaded: {d}"
    except Exception as e:
        return f"err: {e}", 500

@app.route("/")
def home(): return "POST YAML with !!python/object/apply tag"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
