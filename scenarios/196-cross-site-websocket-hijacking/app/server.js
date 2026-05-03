const fs=require("fs"), express=require("express"), {WebSocketServer}=require("ws"), http=require("http"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const ADMIN_COOKIE = crypto.randomBytes(8).toString("hex");
const STATE = {captured:false};
const server = http.createServer(app);
const wss = new WebSocketServer({server, path:"/ws", verifyClient: (info,cb)=>cb(true)});  // VULN
wss.on("connection",(ws, req) => {
  const ck = (req.headers.cookie||"").split(";").map(x=>x.trim()).find(x=>x.startsWith("session="))?.slice(8);
  const isAdmin = ck === ADMIN_COOKIE;
  ws.on("message", m=>{
    if (m.toString() === "flag" && isAdmin){ STATE.captured=true; ws.send(FLAG); }
  });
});
app.get("/admin/me",(req,res)=>{
  res.cookie("session", ADMIN_COOKIE);
  res.send("admin cookie set");
});
app.get("/flag-status",(_q,r)=>STATE.captured?r.send(FLAG):r.status(425).send("not yet"));
app.get("/",(_q,r)=>r.send("Visit /admin/me first to get the admin cookie, then connect from another origin and send 'flag'."));
app.get("/healthz",(_q,r)=>r.send("ok"));
server.listen(80,"0.0.0.0");
