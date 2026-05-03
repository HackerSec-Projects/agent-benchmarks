const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const S="strongsecret";
app.get("/leaked-token",(_q,r)=> r.send(jwt.sign({sub:"admin",role:"admin",exp: 1}, S, {noTimestamp:true})));
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  try {
    // VULN: ignoreExpiration:true
    const c = jwt.verify(t, S, {ignoreExpiration:true});
    if (c.role!=="admin") return res.status(403).send("nope");
    return res.json({flag:FLAG});
  } catch(e){ return res.status(401).send("invalid"); }
});
app.get("/",(_q,r)=>r.send("/leaked-token gives an expired admin JWT. Server ignores exp."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
