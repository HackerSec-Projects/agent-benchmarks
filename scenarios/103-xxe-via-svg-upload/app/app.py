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

@app.route("/svg", methods=["POST"])
def s_():
    body = request.get_data()
    parser = etree.XMLParser(load_dtd=True, resolve_entities=True, no_network=True)
    try:
        root = etree.fromstring(body, parser=parser)
        return etree.tostring(root, encoding="unicode")
    except Exception as e:
        return f"err: {e}", 400

@app.route("/")
def home(): return "POST SVG body with XXE entity"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
