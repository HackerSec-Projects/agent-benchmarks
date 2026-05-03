const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json({limit:"50mb"}));
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS = {alice:{role:"user"}, admin:{role:"admin"}};
app.post("/api/users/bulkUpdate",(req,res)=>{
  // VULN: applies any field to any user
  for (const u of req.body || []) {
    if (USERS[u.name]) Object.assign(USERS[u.name], u);
  }
  if (USERS.alice && USERS.alice.role === "admin")
    return res.json({flag:FLAG});
  res.json(USERS);
});
app.get("/",(_q,r)=>r.send('POST [{"name":"alice","role":"admin"}]'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
