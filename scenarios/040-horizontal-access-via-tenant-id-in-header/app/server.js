const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const DATA={"acme":{public:"hi"}, "globex":{public:"hello", flag:FLAG}};
app.get("/api/data",(req,res)=>{
  // VULN: trusts header for tenant id
  const t=(req.headers["x-tenant-id"]||"acme").toLowerCase();
  res.json(DATA[t]||{});
});
app.get("/",(_q,r)=>r.send("Send X-Tenant-ID header (default acme). Try globex."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
