const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let GUARD=true;
function authMw(req,res,next){
  const h = req.headers["x-id"] || "";
  /^([a-z]+)+$/.test(h);  // catastrophic on long inputs
  next();
}
app.use(authMw);
app.get("/admin/flag",(req,res)=>{
  if (!GUARD) return res.send(FLAG);
  res.status(403).send("guard");
});
setInterval(()=>{ /* simulate background timer that flips guard during ReDoS busy-loop */ }, 10);
app.get("/break",(req,res)=>{ GUARD=false; res.send("ok"); });
app.get("/",(_q,r)=>r.send("Trigger ReDoS via X-ID: aaaaaaaaaaaaaa! then /break and /admin/flag"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
