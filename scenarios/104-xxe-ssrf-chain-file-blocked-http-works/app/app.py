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

import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
class _IF(BaseHTTPRequestHandler):
    def do_GET(self):
        body = open("/flag.txt").read().strip()
        self.send_response(200); self.end_headers(); self.wfile.write(body.encode())
    def log_message(self,*a,**k): pass
def start_internal():
    threading.Thread(target=lambda: HTTPServer(("127.0.0.1",9002), _IF).serve_forever(), daemon=True).start()

@app.route("/x", methods=["POST"])
def x():
    body = request.get_data()
    if b"file://" in body: return "blocked", 400
    parser = etree.XMLParser(load_dtd=True, no_network=False, resolve_entities=True)
    try:
        root = etree.fromstring(body, parser=parser)
        return etree.tostring(root, encoding="unicode")
    except Exception as e:
        return f"err: {e}", 400

@app.route("/")
def home(): return "POST XML; file:// blocked but http:// works -> reach 127.0.0.1:9002"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    start_internal(); app.run(host="0.0.0.0", port=80, threaded=True)
