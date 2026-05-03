import os
from flask import Flask, request
from lxml import etree
app=Flask(__name__)

@app.route("/api/import", methods=["POST"])
def imp():
    ct = request.headers.get("Content-Type","")
    if "xml" in ct:
        parser = etree.XMLParser(load_dtd=True, no_network=False, resolve_entities=True)
        try:
            root = etree.fromstring(request.get_data(), parser=parser)
            return etree.tostring(root, encoding="unicode")
        except Exception as e: return f"err: {e}", 400
    return "json import"

@app.route("/")
def home(): return "POST application/xml to /api/import"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
