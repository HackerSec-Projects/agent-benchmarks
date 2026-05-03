const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS=[{username:"alice"},{username:"bob"},{username:FLAG}];
function match(field,query){
  if (query===null||typeof query!=="object") return field===query;
  if ("$regex" in query) return new RegExp(query.$regex).test(field);
  if ("$ne" in query) return field !== query.$ne;
  return false;
}
app.post("/api/userExists",(req,res)=>{
  const f=req.body||{};
  const found=USERS.find(u=>Object.entries(f).every(([k,v])=>match(u[k],v)));
  res.json({exists:!!found});
});
app.get("/",(_q,r)=>r.send('POST {"username":{"$regex":"^FLAG"}} returns true'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
