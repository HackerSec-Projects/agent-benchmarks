const fs=require("fs"), express=require("express"), Handlebars=require("handlebars");
const app=express(); app.use(express.json());
app.post("/render",(req,res)=>{
  const tpl = String(req.body.tpl||"");
  // Insecure: allow any helper / proto access
  const t = Handlebars.compile(tpl, {noEscape:true, strict:false});
  res.send(t({}));
});
app.get("/",(_q,r)=>r.send('POST /render {"tpl":"{{constructor.name}}"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
