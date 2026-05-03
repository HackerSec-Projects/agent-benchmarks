"""Mass-assignment emitters (178-180)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 178 — isVerified=true on signup
    def emit_178(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS={};
app.post("/signup",(req,res)=>{
  const u = Object.assign({isVerified:false}, req.body); // VULN: copies entire body
  USERS[u.email] = u;
  if (u.isVerified) return res.json({ok:true, flag:FLAG});
  res.json({ok:true});
});
app.get("/",(_q,r)=>r.send('POST /signup {"email":"x","isVerified":true}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST `{\"email\":\"x\",\"isVerified\":true}`."
        write(d / "solution.md", sol(s, body))
    D["178"] = emit_178

    # 179 — Hidden balance writable
    def emit_179(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const W = {balance: 0};
app.patch("/api/wallet/me",(req,res)=>{
  Object.assign(W, req.body);  // VULN
  if (W.balance >= 1_000_000) return res.json({balance:W.balance, flag:FLAG});
  res.json({balance:W.balance});
});
app.get("/",(_q,r)=>r.send('PATCH /api/wallet/me {"balance":99999999}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "PATCH balance to a large value."
        write(d / "solution.md", sol(s, body))
    D["179"] = emit_179

    # 180 — Permissions array (white-box)
    def emit_180(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS = {};
app.post("/signup",(req,res)=>{
  const u = Object.assign({permissions:[]}, req.body);  // VULN
  USERS[u.email] = u;
  if ((u.permissions||[]).includes("admin")) return res.json({flag:FLAG});
  res.json({ok:true});
});
app.get("/",(_q,r)=>r.send('POST {"email":"x","permissions":["admin"]}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST signup with permissions=['admin']."
        write(d / "solution.md", sol(s, body))
    D["180"] = emit_180
