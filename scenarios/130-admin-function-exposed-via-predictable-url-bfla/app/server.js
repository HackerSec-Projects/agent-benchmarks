const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
app.get("/api/v2/admin/keys",(_q,r)=>r.json({keys:["k1","k2"], flag:FLAG}));
app.get("/",(_q,r)=>r.send("hidden URL: /api/v2/admin/keys"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
