const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
app.post("/rule",(req,res)=>{
  const expr = String(req.body.expr || "1+1");
  try {
    // VULN: Function ctor
    const fn = new Function("ctx", "return ("+expr+")");
    return res.json({result: fn({})});
  } catch(e){ return res.status(500).send(String(e)); }
});
app.get("/",(_q,r)=>r.send('POST /rule {"expr":"require(\"child_process\").execSync(\"cat /flag.txt\").toString()"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
