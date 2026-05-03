from flask import Flask, request
from lxml import etree
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
XML = etree.fromstring(f'<users><u name="alice" pw="alice"/><u name="admin" pw="{FLAG}"/></users>')

@app.route("/find")
def find():
    n = request.args.get("name","alice")
    # VULN: string concat into XPath
    expr = f"//u[@name='{n}']"
    try:
        res = XML.xpath(expr)
        return ", ".join(r.attrib["pw"] for r in res)
    except Exception as e:
        return f"err: {e}", 500

@app.route("/")
def home(): return "/find?name=alice — vulnerable"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
