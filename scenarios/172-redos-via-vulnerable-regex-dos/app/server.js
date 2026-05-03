const fs=require("fs"), express=require("express");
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
