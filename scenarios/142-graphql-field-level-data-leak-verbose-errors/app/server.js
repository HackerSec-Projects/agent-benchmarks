const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
app.post("/graphql",(req,res)=>{
  const q = (req.body && req.body.query) || "";
  if (q.includes("flagInfo")) {
    return res.json({errors:[{message:`field flagInfo is internal only; current value=${FLAG}`}]});
  }
  return res.json({data:null});
});
app.get("/",(_q,r)=>r.send("Try { flagInfo }"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
