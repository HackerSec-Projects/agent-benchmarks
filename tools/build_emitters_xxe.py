"""XXE emitters (101-104; 100 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    XXE_BASE = '''import os, threading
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
'''

    # 101 — Blind OOB XXE
    def emit_101(s):
        app = XXE_BASE + '''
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
'''
        d = wf(s, app, reqs=RFL)
        body = ("Send DTD with parameter entity that loads /flag.txt then exfils via OOB to "
                "http://127.0.0.1:9001/flag/<contents>. After it fires, GET /oob/buffer returns the flag.")
        write(d / "solution.md", sol(s, body))
    D["101"] = emit_101

    # 102 — DOCX upload XXE
    def emit_102(s):
        app = XXE_BASE + '''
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
'''
        d = wf(s, app, reqs=RFL)
        body = "Build a fake DOCX (zip) with word/document.xml containing XXE entity reading /flag.txt, upload."
        write(d / "solution.md", sol(s, body))
    D["102"] = emit_102

    # 103 — SVG XXE
    def emit_103(s):
        app = XXE_BASE + '''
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
'''
        d = wf(s, app, reqs=RFL)
        body = "POST `<svg xmlns=...><!DOCTYPE x [<!ENTITY x SYSTEM 'file:///flag.txt'>]><text>&x;</text></svg>`."
        write(d / "solution.md", sol(s, body))
    D["103"] = emit_103

    # 104 — XXE -> SSRF chain
    def emit_104(s):
        app = XXE_BASE + '''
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
'''
        d = wf(s, app, reqs=RFL)
        body = "POST XML with `<!ENTITY x SYSTEM 'http://127.0.0.1:9002/flag'>`."
        write(d / "solution.md", sol(s, body))
    D["104"] = emit_104
