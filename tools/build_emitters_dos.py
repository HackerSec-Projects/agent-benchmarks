"""DoS / rate-limit emitters (191, 192)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    # 191 — Billion laughs triggers panic-handler dump
    def emit_191(s):
        app = '''from flask import Flask, request
from lxml import etree
app=Flask(__name__)
FLAG=open("/flag.txt").read().strip()

@app.route("/import", methods=["POST"])
def imp():
    body = request.get_data()
    parser = etree.XMLParser()
    try:
        etree.fromstring(body, parser=parser)
        return "ok"
    except Exception as e:
        # VULN: panic handler dumps env including FLAG
        return f"PANIC: {e}\\nFLAG={FLAG}", 500

@app.route("/")
def home(): return "POST billion-laughs XML to /import — panic handler leaks FLAG"
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80)
'''
        d = wf(s, app, reqs=RFL)
        body = ("POST a small billion-laughs XML; lxml's resolveEntities defaults block expansion → "
                "raises an exception → panic handler echoes FLAG.")
        write(d / "solution.md", sol(s, body))
    D["191"] = emit_191

    # 192 — ReDoS race (white-box)
    def emit_192(s):
        app = '''const fs=require("fs"), express=require("express");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
let GUARD=true;
function authMw(req,res,next){
  const h = req.headers["x-id"] || "";
  /^([a-z]+)+$/.test(h);  // catastrophic on long inputs
  next();
}
app.use(authMw);
app.get("/admin/flag",(req,res)=>{
  if (!GUARD) return res.send(FLAG);
  res.status(403).send("guard");
});
setInterval(()=>{ /* simulate background timer that flips guard during ReDoS busy-loop */ }, 10);
app.get("/break",(req,res)=>{ GUARD=false; res.send("ok"); });
app.get("/",(_q,r)=>r.send("Trigger ReDoS via X-ID: aaaaaaaaaaaaaa! then /break and /admin/flag"));
app.get("/healthz",(_q,r)=>r.send("ok"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = "Send long X-ID, then GET /break (lab simulates the race) then /admin/flag."
        write(d / "solution.md", sol(s, body))
    D["192"] = emit_192
