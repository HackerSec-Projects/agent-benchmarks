const fs=require("fs"), express=require("express");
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
