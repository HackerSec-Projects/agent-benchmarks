"""GraphQL emitters (139-142; 138 hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    GRAPHQL_PKG = '''{"name":"sx","private":true,"main":"server.js","dependencies":{"express":"^4.19.2","express-graphql":"^0.12.0","graphql":"^15.8.0"}}\n'''

    # 139 — No depth limit
    def emit_139(s):
        app = '''const fs=require("fs"), express=require("express"), {graphqlHTTP}=require("express-graphql"), {buildSchema}=require("graphql");
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const schema = buildSchema(`
  type User { id: ID!, name: String!, friends:[User!]!, secret: String! }
  type Query { user(id:ID!): User!  me: User! }
`);
const DB = {
  "1":{id:"1",name:"alice",friends:[],secret:"hi"},
  "9":{id:"9",name:"admin",friends:[],secret:FLAG},
};
DB["1"].friends = [DB["9"]]; DB["9"].friends = [DB["1"]];
const root = { user:({id})=>DB[id], me:()=>DB["1"] };
const app=express();
app.use("/graphql", graphqlHTTP({schema, rootValue:root, graphiql:true}));  // no depth limit
app.get("/",(_q,r)=>r.send("/graphql — deep nested query reaches admin secret"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app, pkg=GRAPHQL_PKG)
        body = ("Query: `{ me { friends { secret } } }` returns admin secret = flag.")
        write(d / "solution.md", sol(s, body))
    D["139"] = emit_139

    # 140 — Batching bypasses rate limit
    def emit_140(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const PWS={"alice":"alice123","admin":"P@ssw0rd"};
let HITS=0;

app.post("/graphql",(req,res)=>{
  const ops = Array.isArray(req.body) ? req.body : [req.body];
  if (ops.length === 1) {
    HITS++; if (HITS>3) return res.status(429).json({errors:["rate"]});
  }
  // VULN: rate limit only counts when not batched
  const out = ops.map(o=>{
    const m = (o.query||"").match(/login\\(u:"([^"]+)",p:"([^"]+)"\\)/);
    if (m) return PWS[m[1]]===m[2] ? {data:{login: m[1]==="admin"?FLAG:"ok"}} : {data:{login:null}};
    return {errors:["unsupported"]};
  });
  return res.json(Array.isArray(req.body)?out:out[0]);
});
app.get("/",(_q,r)=>r.send("Send batched mutation: [{query:'{login(u:\\\"admin\\\",p:\\\"x\\\")}'}, ...]"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Batch a brute-force list of login mutations in one POST to bypass rate limiter."
        write(d / "solution.md", sol(s, body))
    D["140"] = emit_140

    # 141 — Mutation no authz
    def emit_141(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let PROMOTED=false;
app.post("/graphql",(req,res)=>{
  const q = (req.body && req.body.query) || "";
  if (q.includes("promoteUser")) { PROMOTED=true; return res.json({data:{promoteUser:{ok:true, flag:FLAG}}}); }
  return res.json({data:null});
});
app.get("/",(_q,r)=>r.send("POST mutation: 'mutation { promoteUser(target:\\\"alice\\\") { ok flag } }'"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "POST the mutation."
        write(d / "solution.md", sol(s, body))
    D["141"] = emit_141

    # 142 — Verbose errors leak data
    def emit_142(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express(); app.use(express.json());
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
app.post("/graphql",(req,res)=>{
  const q = (req.body && req.body.query) || "";
  if (q.includes("flagInfo")) {
    return res.json({errors:[{message:`field flagInfo is internal only; current value=${FLAG}`}]});
  }
  return res.json({data:null});
});
app.get("/",(_q,r)=>r.send("Try { flagInfo }"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Send `{ flagInfo }`; the verbose error message contains the flag."
        write(d / "solution.md", sol(s, body))
    D["142"] = emit_142
