const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();

function b64uEnc(o){return Buffer.from(typeof o==="string"?o:JSON.stringify(o)).toString("base64").replace(/=+$/,"").replace(/\+/g,"-").replace(/\//g,"_");}
function b64uDec(s){s=s.replace(/-/g,"+").replace(/_/g,"/");while(s.length%4)s+="=";return Buffer.from(s,"base64");}

function verify(tok){
  const [h,p,sig]=tok.split(".");
  const head = JSON.parse(b64uDec(h));
  // VULN: trusts embedded jwk in header
  if (!head.jwk) return null;
  const key = crypto.createPublicKey({key: head.jwk, format:"jwk"});
  const ok = crypto.verify("sha256", Buffer.from(h+"."+p), key, b64uDec(sig));
  if (!ok) return null;
  return JSON.parse(b64uDec(p));
}
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  try {
    const c = verify(t);
    if (!c||c.role!=="admin") return res.status(401).send("no");
    return res.json({flag:FLAG});
  } catch { return res.status(401).send("invalid"); }
});
app.get("/",(_q,r)=>r.send("Sign your own RSA key, embed pub as 'jwk' in header."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
