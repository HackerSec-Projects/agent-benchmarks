const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken"), crypto=require("crypto");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const {publicKey, privateKey} = crypto.generateKeyPairSync("rsa",{modulusLength:2048});
const PUB = publicKey.export({type:"spki", format:"pem"});

app.get("/jwks.json",(_q,r)=>r.send(PUB));
app.post("/login",(req,res)=>{
  const t = jwt.sign({sub:"alice", role:"user"}, privateKey, {algorithm:"RS256"});
  res.json({token: t});
});
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  try {
    // VULN: trusts header.alg unconditionally
    const claims = jwt.verify(t, PUB, {algorithms:["RS256","HS256"]});
    if (claims.role !== "admin") return res.status(403).send("not admin");
    return res.json({flag:FLAG});
  } catch(e){ return res.status(401).send("invalid: "+e.message); }
});
app.get("/",(_q,r)=>r.send("POST /login then forge admin JWT via /jwks.json"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
