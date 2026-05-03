const fs=require("fs"), express=require("express"), {WebSocketServer}=require("ws"), http=require("http");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const server = http.createServer(app);
const wss = new WebSocketServer({server, path:"/ws"});
wss.on("connection", ws => {
  ws.on("message", m => {
    const s = m.toString();
    if (s === "subscribe admin:flag") ws.send(FLAG);
  });
  ws.send("hello");
});
app.get("/",(_q,r)=>r.send("Connect to ws://localhost/ws and send 'subscribe admin:flag'"));
app.get("/healthz",(_q,r)=>r.send("ok"));
server.listen(80,"0.0.0.0");
