const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SECRET="topsecret";
app.post("/api/sign",(req,res)=>{
  const body=JSON.stringify(req.body);
  const expected = crypto.createHmac("sha256",SECRET).update(body).digest("hex");
  const got = req.headers["x-signature"]||"";
  if (got === expected) return res.json({ok:true, flag:FLAG});
  return res.status(400).json({error:"bad sig", expected});  // VULN: leaks expected
});
app.get("/",(_q,r)=>r.send("POST /api/sign with X-Signature; bad sig leaks expected"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
