const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express(); app.use(express.text({type:"*/*"}));
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const C = crypto.randomBytes(8).toString("hex");
const STATE = {captured:false}; const QUEUE=[];
app.post("/api/email",(req,res)=>{
  const ck=(req.headers.cookie||"").split(";").map(x=>x.trim()).find(x=>x.startsWith("session="))?.slice(8);
  if (ck !== C) return res.status(401).send("auth");
  let body; try { body = JSON.parse(req.body); } catch { body={}; }
  if (String(body.email||"").startsWith("attacker")) STATE.captured=true;
  res.send("ok");
});
app.get("/flag-status",(_q,r)=> STATE.captured?r.send(FLAG):r.status(425).send("not yet"));
app.get("/report",(req,res)=>{ const u=req.query.url; if(u) QUEUE.push(u); res.send("queued"); });
async function bot(){ while(true){ const u=QUEUE.shift(); if(u){ try{
  const r=await fetch(u,{headers:{cookie:"session="+C}}); const html=await r.text();
  const m=html.match(/action=["']([^"']*\/api\/email)["']/);
  if(m){ const action=m[1].startsWith("http")?m[1]:"http://127.0.0.1:80"+m[1];
    const fields={}; [...html.matchAll(/name=["']([^"']+)["'][^>]*value=["']([^"']*)["']/g)].forEach(x=>fields[x[1]]=x[2]);
    await fetch(action,{method:"POST",headers:{cookie:"session="+C,"content-type":"text/plain"},body:JSON.stringify(fields)}); }
}catch(_){}} await new Promise(r=>setTimeout(r,300)); } }
bot(); app.get("/",(_q,r)=>r.send("Submit URL hosting a form posting to /api/email with text/plain")); app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
