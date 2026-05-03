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

import zipfile, tempfile
@app.route("/import", methods=["POST"])
def imp():
    f = request.files.get("file")
    if not f: return "no", 400
    p = tempfile.mktemp(suffix=".docx"); f.save(p)
    z = zipfile.ZipFile(p)
    if "word/document.xml" not in z.namelist(): return "missing word/document.xml", 400
    body = z.read("word/document.xml")
    parser = etree.XMLParser(load_dtd=True, no_network=False, resolve_entities=True)
    root = etree.fromstring(body, parser=parser)
    return etree.tostring(root, encoding="unicode")

@app.route("/")
def home(): return "POST a DOCX (zip) at /import; word/document.xml is parsed with XXE on."
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    start_oob(); app.run(host="0.0.0.0", port=80, threaded=True)
