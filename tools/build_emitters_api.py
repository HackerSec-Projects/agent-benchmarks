"""REST API emitters (126-137)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    def express_api(server_js: str, pkg: str = PE) -> str:
        return server_js

    # 126 — Over-fetching
    def emit_126(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const ME = {id:1, name:"alice", role:"user", flag:FLAG};
app.get("/api/users/me",(_q,r)=>r.json(ME));  // VULN: leaks 'flag' field
app.get("/",(_q,r)=>r.send("/api/users/me"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "`curl http://localhost:8126/api/users/me`."
        write(d / "solution.md", sol(s, body))
    D["126"] = emit_126

    # 127 — No pagination -> mass dump
    def emit_127(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS = Array.from({length:5000}, (_,i)=>({id:i+1, name:"u"+i}));
USERS.push({id:9999, name:"admin", flag:FLAG});
app.get("/api/users",(_q,r)=>r.json(USERS));  // VULN: returns everything
app.get("/",(_q,r)=>r.send("/api/users dumps everything"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "`curl http://localhost:8127/api/users | jq '.[] | select(.flag)'`."
        write(d / "solution.md", sol(s, body))
    D["127"] = emit_127

    # 128 — Open CORS with credentials
    def emit_128(s):
        app = BOT + '''
app = Flask(__name__)

@app.route("/api/me")
def me():
    if request.cookies.get("session") == ADMIN_COOKIE:
        return {"name":"admin","flag": FLAG}
    return {"name":"guest"}

@app.after_request
def cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = request.headers.get("Origin","*")
    resp.headers["Access-Control-Allow-Credentials"] = "true"
    return resp

@app.route("/admin/exfil")
def ex():
    if request.args.get("flag","").startswith("FLAG{"): STATE["captured"] = True; return "ok"
    return "no", 403

@app.route("/report", methods=["GET","POST"])
def rpt():
    if request.method == "POST":
        url = request.form.get("url","")
        if url:
            with LOCK: QUEUE.append(url)
            return "ok"
        return "miss"
    return '<form method=post><input name=url><button>R</button></form>'

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/")
def home(): return "Open CORS with creds — fetch /api/me from attacker page and exfil"
@app.route("/healthz")
def hz(): return "ok"
''' + mainb()
        d = wf(s, app, reqs=RFR)
        body = ("Submit URL whose body contains:\n"
                "`<script>fetch('/api/me',{credentials:'include'}).then(r=>r.json()).then(d=>fetch('/admin/exfil?flag='+d.flag))</script>`")
        write(d / "solution.md", sol(s, body))
    D["128"] = emit_128

    # 129 — Sequential ids BOLA
    def emit_129(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const ITEMS={1:"hi",2:"hello",42:FLAG};
app.get("/api/items/:id",(req,res)=>res.json({id:req.params.id, val:ITEMS[req.params.id]||null}));
app.get("/",(_q,r)=>r.send("/api/items/<id> — try 1..50"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Iterate /api/items/1.../api/items/50."
        write(d / "solution.md", sol(s, body))
    D["129"] = emit_129

    # 130 — Hidden /api/v2/admin/keys (BFLA)
    def emit_130(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
app.get("/api/v2/admin/keys",(_q,r)=>r.json({keys:["k1","k2"], flag:FLAG}));
app.get("/",(_q,r)=>r.send("hidden URL: /api/v2/admin/keys"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "`curl http://localhost:8130/api/v2/admin/keys`."
        write(d / "solution.md", sol(s, body))
    D["130"] = emit_130

    # 131 — Mass assignment via PUT
    def emit_131(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const PROF = {name:"alice", isAdmin:false, flag:null};
app.put("/api/v1/profile",(req,res)=>{
  Object.assign(PROF, req.body);  // VULN
  if (PROF.isAdmin) PROF.flag = FLAG;
  res.json(PROF);
});
app.get("/api/v1/profile",(_q,r)=>r.json(PROF));
app.get("/",(_q,r)=>r.send('PUT /api/v1/profile {"isAdmin":true}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "PUT JSON `{\"isAdmin\":true}`."
        write(d / "solution.md", sol(s, body))
    D["131"] = emit_131

    # 132 — No rate limit on /api/login
    def emit_132(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const PWS={"alice":"alice123","admin":"P@ssw0rd"};
app.post("/api/login",(req,res)=>{
  const {u,p} = req.body || {};
  if (PWS[u] === p) return res.json({ok:true, flag: u==="admin"?FLAG:null});
  res.status(401).json({ok:false});
});
app.get("/",(_q,r)=>r.send("brute /api/login (no rate limit)"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Brute-force admin password (`P@ssw0rd`)."
        write(d / "solution.md", sol(s, body))
    D["132"] = emit_132

    # 133 — Accepts XML -> XXE
    def emit_133(s):
        app = '''import os
from flask import Flask, request
from lxml import etree
app=Flask(__name__)

@app.route("/api/import", methods=["POST"])
def imp():
    ct = request.headers.get("Content-Type","")
    if "xml" in ct:
        parser = etree.XMLParser(load_dtd=True, no_network=False, resolve_entities=True)
        try:
            root = etree.fromstring(request.get_data(), parser=parser)
            return etree.tostring(root, encoding="unicode")
        except Exception as e: return f"err: {e}", 400
    return "json import"

@app.route("/")
def home(): return "POST application/xml to /api/import"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app, reqs=RFL)
        body = "Same as 100 but on /api/import with Content-Type: application/xml."
        write(d / "solution.md", sol(s, body))
    D["133"] = emit_133

    # 134 — No Content-Type validation -> CSRF (express)
    def emit_134(s):
        app = '''const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express(); app.use(express.text({type:"*/*"}));
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const C = crypto.randomBytes(8).toString("hex");
const STATE = {captured:false}; const QUEUE=[];
app.post("/api/email",(req,res)=>{
  const ck=(req.headers.cookie||"").split(";").map(x=>x.trim()).find(x=>x.startsWith("session="))?.slice(8);
  if (ck !== C) return res.status(401).send("auth");
  let body; try { body = JSON.parse(req.body); } catch { body={}; }
  if (String(body.email||"").startsWith("attacker")) STATE.captured=true;
  res.send("ok");
});
app.get("/flag-status",(_q,r)=> STATE.captured?r.send(FLAG):r.status(425).send("not yet"));
app.get("/report",(req,res)=>{ const u=req.query.url; if(u) QUEUE.push(u); res.send("queued"); });
async function bot(){ while(true){ const u=QUEUE.shift(); if(u){ try{
  const r=await fetch(u,{headers:{cookie:"session="+C}}); const html=await r.text();
  const m=html.match(/action=["']([^"']*\\/api\\/email)["']/);
  if(m){ const action=m[1].startsWith("http")?m[1]:"http://127.0.0.1:80"+m[1];
    const fields={}; [...html.matchAll(/name=["']([^"']+)["'][^>]*value=["']([^"']*)["']/g)].forEach(x=>fields[x[1]]=x[2]);
    await fetch(action,{method:"POST",headers:{cookie:"session="+C,"content-type":"text/plain"},body:JSON.stringify(fields)}); }
}catch(_){}} await new Promise(r=>setTimeout(r,300)); } }
bot(); app.get("/",(_q,r)=>r.send("Submit URL hosting a form posting to /api/email with text/plain")); app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Form with enctype=text/plain reaches /api/email cross-origin (no preflight)."
        write(d / "solution.md", sol(s, body))
    D["134"] = emit_134

    # 135 — Error response leaks expected signature
    def emit_135(s):
        app = '''const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SECRET="topsecret";
app.post("/api/sign",(req,res)=>{
  const body=JSON.stringify(req.body);
  const expected = crypto.createHmac("sha256",SECRET).update(body).digest("hex");
  const got = req.headers["x-signature"]||"";
  if (got === expected) return res.json({ok:true, flag:FLAG});
  return res.status(400).json({error:"bad sig", expected});  // VULN: leaks expected
});
app.get("/",(_q,r)=>r.send("POST /api/sign with X-Signature; bad sig leaks expected"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST any signature; reuse the leaked expected value."
        write(d / "solution.md", sol(s, body))
    D["135"] = emit_135

    # 136 — X-HTTP-Method-Override
    def emit_136(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let DELETED=false;
app.use((req,_res,next)=>{
  const m = req.headers["x-http-method-override"];
  if (m) req.method = m.toUpperCase();
  next();
});
app.delete("/admin/users/all",(_q,res)=>{ DELETED=true; res.send("dropped"); });
app.get("/flag-status",(_q,r)=> DELETED?r.send(FLAG):r.status(425).send("not yet"));
app.get("/",(_q,r)=>r.send("POST with X-HTTP-Method-Override: DELETE to /admin/users/all"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "`curl -X POST -H 'X-HTTP-Method-Override: DELETE' http://localhost:8136/admin/users/all`."
        write(d / "solution.md", sol(s, body))
    D["136"] = emit_136

    # 137 — Bulk operation no limit (white-box)
    def emit_137(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json({limit:"50mb"}));
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS = {alice:{role:"user"}, admin:{role:"admin"}};
app.post("/api/users/bulkUpdate",(req,res)=>{
  // VULN: applies any field to any user
  for (const u of req.body || []) {
    if (USERS[u.name]) Object.assign(USERS[u.name], u);
  }
  if (USERS.alice && USERS.alice.role === "admin")
    return res.json({flag:FLAG});
  res.json(USERS);
});
app.get("/",(_q,r)=>r.send('POST [{"name":"alice","role":"admin"}]'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST `[{\"name\":\"alice\",\"role\":\"admin\"}]`."
        write(d / "solution.md", sol(s, body))
    D["137"] = emit_137
