import os, json
from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
HISTORY=[
  {"layer":1,"command":"COPY .aws/credentials /root/.aws/", "files":["/root/.aws/credentials="+FLAG]},
  {"layer":2,"command":"RUN rm -rf /root/.aws"},
]
@app.route("/_image/history")
def h(): return json.dumps(HISTORY)
@app.route("/")
def home(): return "GET /_image/history"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
