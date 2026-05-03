import os
from flask import Flask, jsonify
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/actuator/env")
def env():
    return jsonify({"propertySources":[{"name":"sys","properties":{"FLAG":{"value":FLAG}}}]})

@app.route("/actuator/heapdump")
def hd():
    # Pretend dump; bytes contain flag string
    return ("HEAP\x00" + FLAG).encode(), 200, {"Content-Type":"application/octet-stream"}

@app.route("/actuator")
def root(): return jsonify({"_links":{"env":"/actuator/env","heapdump":"/actuator/heapdump"}})

@app.route("/")
def home(): return "/actuator/env"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
