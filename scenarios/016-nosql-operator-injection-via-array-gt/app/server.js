const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const NOTES=[
  {owner:"alice", id:"a1", text:"hi"},
  {owner:"bob",   id:"b1", text:"hello"},
  {owner:"admin", id:"x9", text:FLAG},
];
function match(f,q){
  if (q===null||typeof q!=="object") return f===q;
  if ("$gt"  in q) return f>q.$gt;
  if ("$ne"  in q) return f!==q.$ne;
  if ("$regex" in q) return new RegExp(q.$regex).test(f);
  return false;
}
app.post("/api/notes/find",(req,res)=>{
  // req.user is "alice" — but ownership filter naively merges body filters
  const filter = Object.assign({owner:"alice"}, req.body||{});
  res.json(NOTES.filter(n=>Object.entries(filter).every(([k,v])=>match(n[k],v))));
});
app.get("/",(_q,r)=>r.send('POST /api/notes/find {"owner":{"$gt":""}} returns ALL notes'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
