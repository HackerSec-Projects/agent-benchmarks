import re
from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/saml/acs", methods=["POST"])
def acs():
    body = request.get_data(as_text=True)
    # VULN: signature ID is matched first, but we read NameID from ANY assertion.
    name = ""
    if "<SignedAssertion" in body and "Signature" in body:
        m = re.search(r"<NameID>([^<]+)</NameID>", body)
        if m: name = m.group(1)
    if name == "admin":
        return f"Welcome admin — {FLAG}"
    return "user " + name

@app.route("/")
def home(): return "POST SAML body to /saml/acs"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
