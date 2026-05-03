const fs=require("fs"), express=require("express"), _=require("lodash");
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
