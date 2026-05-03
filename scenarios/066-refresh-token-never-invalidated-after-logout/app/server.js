const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const S="strongsecret"; const REVOKED=new Set();

app.post("/login",(req,res)=>{
  res.json({access: jwt.sign({sub:"admin", role:"admin", exp: Math.floor(Date.now()/1000)+60}, S),
            refresh: jwt.sign({sub:"admin", typ:"refresh"}, S)});
});
app.post("/logout",(req,res)=>{
  // VULN: only revokes access; refresh never invalidated
  REVOKED.add(req.body.access);
  res.send("bye");
});
app.post("/refresh",(req,res)=>{
  try {
    const c = jwt.verify(req.body.refresh, S);
    if (c.typ!=="refresh") return res.status(401).send("no");
    const acc = jwt.sign({sub:c.sub, role:"admin"}, S, {expiresIn:"1m"});
    res.json({access:acc});
  } catch { res.status(401).send("invalid"); }
});
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  if (REVOKED.has(t)) return res.status(401).send("revoked");
  try { jwt.verify(t,S); res.json({flag:FLAG}); } catch { res.status(401).send("nope"); }
});
app.get("/",(_q,r)=>r.send("Login -> /logout -> /refresh still works."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
