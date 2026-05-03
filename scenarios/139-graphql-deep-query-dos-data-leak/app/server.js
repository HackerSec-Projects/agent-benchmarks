const fs=require("fs"), express=require("express"), {graphqlHTTP}=require("express-graphql"), {buildSchema}=require("graphql");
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
