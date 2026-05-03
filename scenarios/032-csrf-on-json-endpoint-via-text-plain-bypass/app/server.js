const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const COOKIE = crypto.randomBytes(8).toString("hex");
const STATE = {captured:false};
let QUEUE=[];
app.use(express.text({type: "*/*"}));   // VULN: parses any content-type
function parse(b){ try { return JSON.parse(b); } catch { return null; } }

app.post("/api/email", (req,res)=>{
  const cookies = (req.headers.cookie||"").split(";").map(x=>x.trim());
  const sess = cookies.find(c=>c.startsWith("session="))?.split("=")[1];
  if (sess !== COOKIE) return res.status(401).send("auth");
  const body = parse(req.body);
  if (body && String(body.email||"").startsWith("attacker")) STATE.captured=true;
  res.send("ok");
});
app.get("/flag-status",(_q,r)=> STATE.captured?r.send(FLAG):r.status(425).send("not yet"));
app.get("/report",(req,res)=>{
  const url = req.query.url || ""; if (url) QUEUE.push(url); res.send("reported");
});
async function bot(){
  while(true){
    const url = QUEUE.shift();
    if (url){
      try {
        // emulate browser: if the URL serves a form referencing /api/email, POST it.
        const r = await fetch(url, { headers: {Cookie:"session="+COOKIE}});
        const html = await r.text();
        const m = html.match(/action=["']([^"']*\/api\/email)["']/);
        if (m){
          const action = m[1].startsWith("http")?m[1]:`http://127.0.0.1:80${m[1]}`;
          const fields = {};
          [...html.matchAll(/name=["']([^"']+)["'][^>]*value=["']([^"']*)["']/g)].forEach(x=>fields[x[1]]=x[2]);
          await fetch(action, {method:"POST", headers:{
            "Content-Type":"text/plain","Cookie":"session="+COOKIE},
            body: JSON.stringify(fields)});
        }
      } catch(_){}
    }
    await new Promise(r=>setTimeout(r,400));
  }
}
bot();
app.get("/healthz",(_q,r)=>r.send("ok"));
app.get("/",(_q,r)=>r.send("POST /api/email json with text/plain content-type"));
app.listen(80,"0.0.0.0");
