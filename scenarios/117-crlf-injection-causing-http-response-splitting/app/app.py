from flask import Flask, request, Response
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/redir")
def r():
    target = request.args.get("to","/")
    # VULN: builds raw HTTP using user input
    body = f"HTTP/1.1 302 Found\r\nLocation: {target}\r\n\r\n"
    return Response(body, mimetype="text/plain")

@app.route("/admin/exfil")
def ex():
    return f"OK {FLAG}"

@app.route("/")
def home(): return "/redir?to=...    (CRLF injection on Location)"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
