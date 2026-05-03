const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SPEC = {openapi:"3.0", paths:{"/api/_debug/dump":{get:{description:"internal"}}}};
app.get("/api-docs",(_q,r)=>r.json(SPEC));
app.get("/api/_debug/dump",(_q,r)=>r.json({flag:FLAG}));
app.get("/",(_q,r)=>r.send("/api-docs lists internal endpoints"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
