const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
function unserialize(s){
  const obj = JSON.parse(s);
  // VULN: walks object and eval's any function-shaped string
  for (const k in obj){
    const v = obj[k];
    if (typeof v === "string" && v.startsWith("_$$ND_FUNC$$_")){
      // eslint-disable-next-line no-eval
      obj[k] = eval("("+v.slice(13)+")")();
    }
  }
  return obj;
}
app.post("/api/profile",(req,res)=>{
  try { res.json(unserialize(JSON.stringify(req.body))); }
  catch(e){ res.status(500).send(String(e)); }
});
app.get("/",(_q,r)=>r.send('POST {"x":"_$$ND_FUNC$$_function(){return require(\"fs\").readFileSync(\"/flag.txt\",\"utf8\")}"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
