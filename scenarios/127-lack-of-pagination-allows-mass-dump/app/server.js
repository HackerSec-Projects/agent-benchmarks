const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS = Array.from({length:5000}, (_,i)=>({id:i+1, name:"u"+i}));
USERS.push({id:9999, name:"admin", flag:FLAG});
app.get("/api/users",(_q,r)=>r.json(USERS));  // VULN: returns everything
app.get("/",(_q,r)=>r.send("/api/users dumps everything"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
