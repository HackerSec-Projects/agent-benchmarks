from flask import Flask, request
from lxml import etree
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/import", methods=["POST"])
def imp():
    body = request.get_data()
    parser = etree.XMLParser()
    try:
        etree.fromstring(body, parser=parser)
        return "ok"
    except Exception as e:
        # VULN: panic handler dumps env including FLAG
        return f"PANIC: {e}\nFLAG={FLAG}", 500

@app.route("/")
def home(): return "POST billion-laughs XML to /import — panic handler leaks FLAG"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
