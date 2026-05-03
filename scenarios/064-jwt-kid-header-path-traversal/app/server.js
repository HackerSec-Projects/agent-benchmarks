const fs=require("fs"), path=require("path"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
fs.writeFileSync("/etc/keys/key1.pem","secret-1"); fs.mkdirSync("/etc/keys",{recursive:true});
fs.writeFileSync("/etc/keys/key1.pem","secret-1");
fs.writeFileSync("/proc/self/cmdline-fake","NULLBYTES");

function b64uEnc(o){return Buffer.from(JSON.stringify(o)).toString("base64").replace(/=+$/,"").replace(/\+/g,"-").replace(/\//g,"_");}
function b64uDec(s){s=s.replace(/-/g,"+").replace(/_/g,"/");while(s.length%4)s+="=";return Buffer.from(s,"base64");}
function verify(tok){
  const [h,p,sig]=tok.split(".");
  const head = JSON.parse(b64uDec(h));
  // VULN: kid traversal allowed
  let key;
  try { key = fs.readFileSync(path.join("/etc/keys", head.kid||"key1.pem")); }
  catch { return null; }
  const expected = crypto.createHmac("sha256", key).update(h+"."+p).digest("base64").replace(/=+$/,"").replace(/\+/g,"-").replace(/\//g,"_");
  if (expected !== sig) return null;
  return JSON.parse(b64uDec(p));
}
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\s+/,"");
  const c = verify(t);
  if (!c||c.role!=="admin") return res.status(401).send("no");
  res.json({flag:FLAG});
});
app.get("/dev/null2",(_q,r)=>r.send(""));
app.get("/",(_q,r)=>r.send("kid is path-traversable. Try kid:'../../dev/null' and sign with empty key."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
