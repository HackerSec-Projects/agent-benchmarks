const fs=require("fs"), express=require("express"), nj=require("nunjucks");
const app=express();
app.get("/preview",(req,res)=>{
  const t = req.query.t || "Hello";
  // VULN: renders user template
  res.send(nj.renderString(t, {}));
});
app.get("/",(_q,r)=>r.send("/preview?t={{7*7}}"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
