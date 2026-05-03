const fs=require("fs"), express=require("express");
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
