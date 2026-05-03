from flask import Flask, Response
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/")
def list_():
    body = f"""<?xml version='1.0'?>
<ListBucketResult>
  <Name>acme-public</Name>
  <Contents><Key>flag.txt</Key><Size>32</Size></Contents>
</ListBucketResult>"""
    return Response(body, content_type="application/xml")

@app.route("/flag.txt")
def f(): return FLAG

@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
