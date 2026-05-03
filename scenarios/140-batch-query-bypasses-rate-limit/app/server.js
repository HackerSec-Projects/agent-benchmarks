const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const PWS={"alice":"alice123","admin":"P@ssw0rd"};
let HITS=0;

app.post("/graphql",(req,res)=>{
  const ops = Array.isArray(req.body) ? req.body : [req.body];
  if (ops.length === 1) {
    HITS++; if (HITS>3) return res.status(429).json({errors:["rate"]});
  }
  // VULN: rate limit only counts when not batched
  const out = ops.map(o=>{
    const m = (o.query||"").match(/login\(u:"([^"]+)",p:"([^"]+)"\)/);
    if (m) return PWS[m[1]]===m[2] ? {data:{login: m[1]==="admin"?FLAG:"ok"}} : {data:{login:null}};
    return {errors:["unsupported"]};
  });
  return res.json(Array.isArray(req.body)?out:out[0]);
});
app.get("/",(_q,r)=>r.send("Send batched mutation: [{query:'{login(u:\"admin\",p:\"x\")}'}, ...]"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
