const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let PROMOTED=false;
app.post("/graphql",(req,res)=>{
  const q = (req.body && req.body.query) || "";
  if (q.includes("promoteUser")) { PROMOTED=true; return res.json({data:{promoteUser:{ok:true, flag:FLAG}}}); }
  return res.json({data:null});
});
app.get("/",(_q,r)=>r.send("POST mutation: 'mutation { promoteUser(target:\"alice\") { ok flag } }'"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
