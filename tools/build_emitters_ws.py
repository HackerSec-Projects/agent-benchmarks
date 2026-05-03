"""WebSockets (195, 196) — Express + ws lib."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    WS_PKG = '{"name":"sx","private":true,"main":"server.js","dependencies":{"express":"^4.19.2","ws":"^8.18.0"}}\n'

    # 195 — WS no auth
    def emit_195(s):
        app = '''const fs=require("fs"), express=require("express"), {WebSocketServer}=require("ws"), http=require("http");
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
'''
        d = we(s, app, pkg=WS_PKG)
        body = ("```bash\n"
                "websocat ws://localhost:8195/ws <<< 'subscribe admin:flag'\n"
                "```")
        write(d / "solution.md", sol(s, body))
    D["195"] = emit_195

    # 196 — CSWSH (origin not validated)
    def emit_196(s):
        app = '''const fs=require("fs"), express=require("express"), {WebSocketServer}=require("ws"), http=require("http"), crypto=require("crypto");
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
'''
        d = we(s, app, pkg=WS_PKG)
        body = "GET /admin/me to obtain the admin session cookie, then connect via WS sending 'flag'."
        write(d / "solution.md", sol(s, body))
    D["196"] = emit_196
