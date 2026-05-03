const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const ITEMS={1:"hi",2:"hello",42:FLAG};
app.get("/api/items/:id",(req,res)=>res.json({id:req.params.id, val:ITEMS[req.params.id]||null}));
app.get("/",(_q,r)=>r.send("/api/items/<id> — try 1..50"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
