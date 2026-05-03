import os, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from flask import Flask, request
from lxml import etree
app=Flask(__name__)

class _OOB(BaseHTTPRequestHandler):
    BUFFER = []
    def do_GET(self):
        _OOB.BUFFER.append(self.path)
        self.send_response(200); self.end_headers(); self.wfile.write(b"")
    def log_message(self,*a,**k): pass

def start_oob():
    threading.Thread(target=lambda: HTTPServer(("127.0.0.1",9001), _OOB).serve_forever(), daemon=True).start()

@app.route("/quote", methods=["POST"])
def q():
    body = request.get_data()
    parser = etree.XMLParser(load_dtd=True, no_network=False, resolve_entities=True)
    try:
        etree.fromstring(body, parser=parser)
    except Exception as e:
        return f"err: {e}", 400
    return "queued"

@app.route("/oob/buffer")
def buf():
    if any("/flag/" in p for p in _OOB.BUFFER):
        return open("/flag.txt").read()
    return "no", 425

@app.route("/")
def home(): return "POST XML to /quote with external DTD pointing at internal /oob/<flag>"
@app.route("/healthz")
def hz(): return "ok"

if __name__=="__main__":
    start_oob(); app.run(host="0.0.0.0", port=80, threaded=True)
