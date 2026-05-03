"""Cloud / Container emitters (187-190)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 187 — Public S3 bucket emulator
    def emit_187(s):
        app = '''from flask import Flask, Response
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
'''
        d = wf(s, app)
        body = "GET / lists keys, GET /flag.txt returns the flag."
        write(d / "solution.md", sol(s, body))
    D["187"] = emit_187

    # 188 — Docker layer secret (white-box)
    def emit_188(s):
        # We expose the layer history endpoint that includes a "removed" file content
        app = '''import os, json
from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
HISTORY=[
  {"layer":1,"command":"COPY .aws/credentials /root/.aws/", "files":["/root/.aws/credentials="+FLAG]},
  {"layer":2,"command":"RUN rm -rf /root/.aws"},
]
@app.route("/_image/history")
def h(): return json.dumps(HISTORY)
@app.route("/")
def home(): return "GET /_image/history"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8188/_image/history` reveals the credentials baked into a removed layer."
        write(d / "solution.md", sol(s, body))
    D["188"] = emit_188

    # 189 — Lambda over-permissioned (simulator)
    def emit_189(s):
        app = '''from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
BUCKET = {"acme/flag.txt": FLAG, "acme/public.txt": "hi"}

@app.route("/lambda/invoke", methods=["POST"])
def inv():
    key = request.get_json(force=True).get("key","")
    # IAM allows s3:GetObject on any prefix
    if key in BUCKET: return BUCKET[key]
    return "404", 404

@app.route("/")
def home(): return 'POST /lambda/invoke {"key":"acme/flag.txt"}'
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "POST `{\"key\":\"acme/flag.txt\"}`."
        write(d / "solution.md", sol(s, body))
    D["189"] = emit_189

    # 190 — Gateway no auth on internal route
    def emit_190(s):
        app = '''from flask import Flask
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/v1/internal/flag")
def f(): return FLAG

@app.route("/")
def home(): return "/v1/internal/flag (no auth)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app)
        body = "`curl http://localhost:8190/v1/internal/flag`."
        write(d / "solution.md", sol(s, body))
    D["190"] = emit_190
