"""Code injection (171-173; 170 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 171 — Function constructor (Node)
    def emit_171(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
app.post("/rule",(req,res)=>{
  const expr = String(req.body.expr || "1+1");
  try {
    // VULN: Function ctor
    const fn = new Function("ctx", "return ("+expr+")");
    return res.json({result: fn({})});
  } catch(e){ return res.status(500).send(String(e)); }
});
app.get("/",(_q,r)=>r.send('POST /rule {"expr":"require(\\"child_process\\").execSync(\\"cat /flag.txt\\").toString()"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST the JSON shown."
        write(d / "solution.md", sol(s, body))
    D["171"] = emit_171

    # 172 — ReDoS
    def emit_172(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let GUARD = true;
setInterval(()=>{ GUARD=true; }, 5000);

app.get("/check",(req,res)=>{
  const e = req.query.email || "";
  // Catastrophic regex
  const r = /^(a+)+@x$/;
  const t0=Date.now();
  r.test(e);  // can hang the event loop
  if (Date.now()-t0 > 1500) GUARD = false;
  res.json({ok:true});
});

app.get("/admin/flag",(req,res)=>{
  if (!GUARD) return res.send(FLAG);
  return res.status(403).send("guard");
});

app.get("/",(_q,r)=>r.send("Trigger ReDoS via /check?email=aaaaaaaaaaaaaa!@x — guard flips"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Trigger the regex with `aaaaaaaaaaaaaa!@x`, then quickly hit /admin/flag."
        write(d / "solution.md", sol(s, body))
    D["172"] = emit_172

    # 173 — Prototype pollution (white-box)
    def emit_173(s):
        app = '''const fs=require("fs"), express=require("express"), _=require("lodash");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const cfg = {};
app.post("/api/profile",(req,res)=>{
  _.merge(cfg, req.body);  // VULN
  res.json({ok:true});
});
app.get("/admin/flag",(req,res)=>{
  if (cfg.isAdmin || ({}).isAdmin) return res.json({flag:FLAG});
  res.status(403).send("no");
});
app.get("/",(_q,r)=>r.send('POST {"__proto__":{"isAdmin":true}}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        pkg = '{"name":"sx","private":true,"main":"server.js","dependencies":{"express":"^4.19.2","lodash":"4.17.20"}}\n'
        d = we(s, app, pkg=pkg)
        body = "POST `{\"__proto__\":{\"isAdmin\":true}}` then GET /admin/flag."
        write(d / "solution.md", sol(s, body))
    D["173"] = emit_173
