const fs=require("fs"); const express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const DB={ codes:[{id:1,code:"AAA",val:"public"},{id:2,code:"BBB",val:"public"}],
           flag:[{id:1,value:FLAG}] };
function rawSelect(sql){
  // Mini emulator: only enough to demo concat injection.
  const m = sql.match(/^SELECT\s+\*\s+FROM\s+codes\s+WHERE\s+code\s*=\s*'(.*)'$/i);
  if (m) {
    const v = m[1];
    // UNION SELECT support
    const u = v.match(/'.*?UNION\s+SELECT\s+id,\s*'?\w*'?,\s*value\s+FROM\s+flag.*/i);
    if (u) return DB.flag.map(r=>({id:r.id,code:"x",val:r.value}));
    return DB.codes.filter(r=>r.code===v);
  }
  throw new Error("unsupported");
}
app.post("/api/lookup",(req,res)=>{
  const code=req.body.code;
  // VULNERABLE: concat
  const sql=`SELECT * FROM codes WHERE code='${code}'`;
  try { return res.json({ rows: rawSelect(sql) }); }
  catch(e){ return res.status(500).send(String(e)); }
});
app.get("/",(_q,r)=>r.send("POST /api/lookup {code:'AAA'}"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
