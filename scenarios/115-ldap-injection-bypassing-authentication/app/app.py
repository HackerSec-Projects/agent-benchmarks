from flask import Flask, request
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()
LDAP_DB=[{"uid":"alice","pw":"alice"},{"uid":"admin","pw":"strong"}]

def ldap_match(filter_str, dataset):
    # Tiny emulator: supports (uid=X)(uid=*) wildcard
    import re
    parts = re.findall(r"\(([^()]+)\)", filter_str)
    def ok(rec):
        for p in parts:
            if "=" in p:
                k,v = p.split("=",1)
                if v == "*": continue
                if rec.get(k) != v: return False
        return True
    return [r for r in dataset if ok(r)]

@app.route("/login", methods=["POST"])
def login():
    u = request.form.get("u",""); p = request.form.get("p","")
    # VULN: concatenation
    f = f"(&(uid={u})(pw={p}))"
    res = ldap_match(f, LDAP_DB)
    if res and res[0]["uid"] == "admin":
        return f"OK {FLAG}"
    if res: return "OK"
    return "no", 401

@app.route("/")
def home(): return "POST /login. Try u=admin)(uid=*  p=*"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
