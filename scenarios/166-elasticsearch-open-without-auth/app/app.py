from flask import Flask, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/_search")
def s_(): return jsonify({"hits":{"hits":[{"_index":"admin","_source":{"flag":FLAG}}]}})
@app.route("/")
def home(): return "/_search"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
