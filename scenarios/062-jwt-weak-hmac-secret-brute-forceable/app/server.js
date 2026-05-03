const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SECRET="qwerty";   // weak

app.post("/login",(req,res)=>{
  res.json({token: jwt.sign({sub:"alice", role:"user"}, SECRET)});
});
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  try {
    const c = jwt.verify(t, SECRET);
    if (c.role !== "admin") return res.status(403).send("nope");
    return res.json({flag:FLAG});
  } catch(e){ return res.status(401).send("invalid"); }
});
app.get("/",(_q,r)=>r.send("Login, then crack the HS256 secret with a small wordlist."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
