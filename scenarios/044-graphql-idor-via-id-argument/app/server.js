const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const NOTES={"a1":{owner:"alice",text:"hi"},"x9":{owner:"admin",text:FLAG}};
app.post("/graphql",(req,res)=>{
  const q = req.body && req.body.query || "";
  const m = q.match(/note\(id:\s*"([^"]+)"\)/);
  if (m) return res.json({data:{note: NOTES[m[1]] || null}});
  return res.json({errors:[{message:"unsupported"}]});
});
app.get("/",(_q,r)=>r.send('POST /graphql {"query":"{note(id:\"a1\"){owner text}}"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
