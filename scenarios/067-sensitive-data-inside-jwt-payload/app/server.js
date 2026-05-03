const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const S="strongsecret";
const PRIV_API_KEY = "pak_" + Math.random().toString(16).slice(2);

app.get("/login",(req,res)=>{
  res.json({token: jwt.sign({sub:"alice", role:"user", api_key: PRIV_API_KEY}, S)});
});
app.get("/admin/flag",(req,res)=>{
  if (req.headers["x-api-key"] === PRIV_API_KEY) return res.json({flag:FLAG});
  return res.status(401).send("no");
});
app.get("/",(_q,r)=>r.send("Login then base64-decode JWT payload to get api_key, then call /admin/flag with X-API-Key."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
