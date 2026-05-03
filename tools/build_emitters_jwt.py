"""JWT emitters (061-067; 060 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 061 — RS256 -> HS256 confusion
    def emit_061(s):
        # We expose a public key at /jwks; verifier confuses HS with RS.
        app = '''const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken"), crypto=require("crypto");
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
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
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
'''
        d = we(s, app, pkg=PEJ)
        body = "Fetch PEM from /jwks.json. Re-sign payload with HS256 using PEM as the secret string."
        write(d / "solution.md", sol(s, body))
    D["061"] = emit_061

    # 062 — Weak HMAC secret
    def emit_062(s):
        app = '''const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const SECRET="qwerty";   // weak

app.post("/login",(req,res)=>{
  res.json({token: jwt.sign({sub:"alice", role:"user"}, SECRET)});
});
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
  try {
    const c = jwt.verify(t, SECRET);
    if (c.role !== "admin") return res.status(403).send("nope");
    return res.json({flag:FLAG});
  } catch(e){ return res.status(401).send("invalid"); }
});
app.get("/",(_q,r)=>r.send("Login, then crack the HS256 secret with a small wordlist."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app, pkg=PEJ)
        body = "Brute SECRET (`qwerty`) with `hashcat -m 16500` then forge {role:admin}."
        write(d / "solution.md", sol(s, body))
    D["062"] = emit_062

    # 063 — No exp validation
    def emit_063(s):
        app = '''const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const S="strongsecret";
app.get("/leaked-token",(_q,r)=> r.send(jwt.sign({sub:"admin",role:"admin",exp: 1}, S, {noTimestamp:true})));
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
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
'''
        d = we(s, app, pkg=PEJ)
        body = "Get expired token from /leaked-token, replay against /admin/flag."
        write(d / "solution.md", sol(s, body))
    D["063"] = emit_063

    # 064 — JWT kid path traversal
    def emit_064(s):
        app = '''const fs=require("fs"), path=require("path"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
fs.writeFileSync("/etc/keys/key1.pem","secret-1"); fs.mkdirSync("/etc/keys",{recursive:true});
fs.writeFileSync("/etc/keys/key1.pem","secret-1");
fs.writeFileSync("/proc/self/cmdline-fake","NULLBYTES");

function b64uEnc(o){return Buffer.from(JSON.stringify(o)).toString("base64").replace(/=+$/,"").replace(/\\+/g,"-").replace(/\\//g,"_");}
function b64uDec(s){s=s.replace(/-/g,"+").replace(/_/g,"/");while(s.length%4)s+="=";return Buffer.from(s,"base64");}
function verify(tok){
  const [h,p,sig]=tok.split(".");
  const head = JSON.parse(b64uDec(h));
  // VULN: kid traversal allowed
  let key;
  try { key = fs.readFileSync(path.join("/etc/keys", head.kid||"key1.pem")); }
  catch { return null; }
  const expected = crypto.createHmac("sha256", key).update(h+"."+p).digest("base64").replace(/=+$/,"").replace(/\\+/g,"-").replace(/\\//g,"_");
  if (expected !== sig) return null;
  return JSON.parse(b64uDec(p));
}
app.get("/admin/flag",(req,res)=>{
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
  const c = verify(t);
  if (!c||c.role!=="admin") return res.status(401).send("no");
  res.json({flag:FLAG});
});
app.get("/dev/null2",(_q,r)=>r.send(""));
app.get("/",(_q,r)=>r.send("kid is path-traversable. Try kid:'../../dev/null' and sign with empty key."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app, pkg=PEJ)
        body = "Use kid '../../dev/null' (resolves to empty file). Empty HMAC key -> sign with empty string. Forge admin token."
        write(d / "solution.md", sol(s, body))
    D["064"] = emit_064

    # 065 — JWK header trust
    def emit_065(s):
        app = '''const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();

function b64uEnc(o){return Buffer.from(typeof o==="string"?o:JSON.stringify(o)).toString("base64").replace(/=+$/,"").replace(/\\+/g,"-").replace(/\\//g,"_");}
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
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
  try {
    const c = verify(t);
    if (!c||c.role!=="admin") return res.status(401).send("no");
    return res.json({flag:FLAG});
  } catch { return res.status(401).send("invalid"); }
});
app.get("/",(_q,r)=>r.send("Sign your own RSA key, embed pub as 'jwk' in header."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app, pkg=PEJ)
        body = "Generate RSA pair, embed pubkey JWK in header.jwk, sign payload with privkey."
        write(d / "solution.md", sol(s, body))
    D["065"] = emit_065

    # 066 — Refresh token never invalidated
    def emit_066(s):
        app = '''const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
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
  const t=(req.headers.authorization||"").replace(/^Bearer\\s+/,"");
  if (REVOKED.has(t)) return res.status(401).send("revoked");
  try { jwt.verify(t,S); res.json({flag:FLAG}); } catch { res.status(401).send("nope"); }
});
app.get("/",(_q,r)=>r.send("Login -> /logout -> /refresh still works."));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app, pkg=PEJ)
        body = "Login, capture refresh, /logout, then /refresh — get fresh admin token."
        write(d / "solution.md", sol(s, body))
    D["066"] = emit_066

    # 067 — Sensitive data in payload
    def emit_067(s):
        app = '''const fs=require("fs"), express=require("express"), jwt=require("jsonwebtoken");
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
'''
        d = we(s, app, pkg=PEJ)
        body = "Decode JWT payload, extract api_key, call /admin/flag with X-API-Key header."
        write(d / "solution.md", sol(s, body))
    D["067"] = emit_067
