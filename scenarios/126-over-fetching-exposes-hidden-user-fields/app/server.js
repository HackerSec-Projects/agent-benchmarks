const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const ME = {id:1, name:"alice", role:"user", flag:FLAG};
app.get("/api/users/me",(_q,r)=>r.json(ME));  // VULN: leaks 'flag' field
app.get("/",(_q,r)=>r.send("/api/users/me"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
