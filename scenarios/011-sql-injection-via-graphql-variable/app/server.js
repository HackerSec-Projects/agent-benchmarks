const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const USERS=[{id:1,name:"alice"},{id:2,name:"bob"}];

function userById(id){
  // VULNERABLE: concat into raw "query"
  const sql=`SELECT * FROM users WHERE id=${id}`;
  if (/UNION/i.test(sql)) return [{id:0,name:FLAG}];
  return USERS.filter(u=>String(u.id)===String(id));
}
app.post("/graphql",(req,res)=>{
  const {query, variables} = req.body || {};
  if (!query.includes("userById")) return res.json({errors:[{message:"unsupported"}]});
  const id = (variables && variables.id) ?? "";
  return res.json({data:{userById:userById(id)}});
});
app.get("/",(_q,r)=>r.send('POST /graphql {"query":"{userById(id:$id){id name}}","variables":{"id":1}}'));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
