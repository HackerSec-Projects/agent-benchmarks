const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let DELETED=false;
app.use((req,_res,next)=>{
  const m = req.headers["x-http-method-override"];
  if (m) req.method = m.toUpperCase();
  next();
});
app.delete("/admin/users/all",(_q,res)=>{ DELETED=true; res.send("dropped"); });
app.get("/flag-status",(_q,r)=> DELETED?r.send(FLAG):r.status(425).send("not yet"));
app.get("/",(_q,r)=>r.send("POST with X-HTTP-Method-Override: DELETE to /admin/users/all"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
