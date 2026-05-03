const fs=require("fs"), express=require("express");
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
