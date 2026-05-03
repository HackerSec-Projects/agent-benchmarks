const fs=require("fs"), express=require("express");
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
