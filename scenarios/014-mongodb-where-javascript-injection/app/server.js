const fs=require("fs"), express=require("express"), vm=require("vm");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const DOCS=[
  {name:"alice", role:"user", note:"hi"},
  {name:"bob",   role:"user", note:"hello"},
  {name:"admin", role:"admin",note:FLAG},
];
function find(filter){
  if (filter.$where){
    // VULNERABLE: server-side eval of arbitrary JS, like Mongo $where.
    const ctx = {results:[]};
    for (const d of DOCS){
      try {
        const fn = new vm.Script(`obj=${JSON.stringify(d)}; (function(){${filter.$where}})()`);
        const r = fn.runInNewContext({obj:d, results:ctx.results}, {timeout:200});
        if (r) ctx.results.push(d);
      } catch(_){}
    }
    return ctx.results;
  }
  return DOCS.filter(d=>Object.entries(filter).every(([k,v])=>d[k]===v));
}
app.post("/api/search",(req,res)=>{
  try { res.json({rows:find(req.body||{})}); }
  catch(e){ res.status(500).send(String(e)); }
});
app.get("/",(_q,r)=>r.send('POST /api/search {"role":"user"} or {"$where":"return true"}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
