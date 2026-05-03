"""CSRF emitters (031-035; 030 is hand-crafted)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    def csrf_app(extra_routes: str) -> str:
        return BOT + '''
app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

@app.before_request
def _be_admin():
    if request.cookies.get("session") == ADMIN_COOKIE:
        session["user"] = "admin"

''' + extra_routes + '''

@app.route("/report", methods=["GET","POST"])
def report():
    if request.method == "POST":
        url = request.form.get("url","")
        if url:
            with LOCK: QUEUE.append(url)
            return "Reported."
        return "missing url"
    return ('<form method=post><input name=url size=80><button>Report</button></form>')

@app.route("/flag-status")
def fs():
    return (FLAG, 200) if STATE["captured"] else ("not yet", 425)

@app.route("/healthz")
def hz(): return "ok"
''' + mainb()

    # 031 — GET-based money transfer
    def emit_031(s):
        routes = '''
@app.route("/transfer")
def transfer():
    if session.get("user") != "admin": return "auth", 401
    to = request.args.get("to",""); amt = request.args.get("amount","0")
    if to.startswith("attacker") and float(amt) > 0:
        STATE["captured"] = True
    return f"transferred {amt} to {to}"

@app.route("/")
def home(): return "use /report to make admin visit a URL"
'''
        d = wf(s, csrf_app(routes), reqs=RFR)
        body = "Submit `http://127.0.0.1:80/transfer?to=attacker1&amount=999` to /report."
        write(d / "solution.md", sol(s, body))
    D["031"] = emit_031

    # 032 — JSON via text/plain
    def emit_032(s):
        app = '''const fs=require("fs"), express=require("express"), crypto=require("crypto");
const app=express();
const FLAG=fs.readFileSync("/flag.txt","utf8").trim();
const COOKIE = crypto.randomBytes(8).toString("hex");
const STATE = {captured:false};
let QUEUE=[];
app.use(express.text({type: "*/*"}));   // VULN: parses any content-type
function parse(b){ try { return JSON.parse(b); } catch { return null; } }

app.post("/api/email", (req,res)=>{
  const cookies = (req.headers.cookie||"").split(";").map(x=>x.trim());
  const sess = cookies.find(c=>c.startsWith("session="))?.split("=")[1];
  if (sess !== COOKIE) return res.status(401).send("auth");
  const body = parse(req.body);
  if (body && String(body.email||"").startsWith("attacker")) STATE.captured=true;
  res.send("ok");
});
app.get("/flag-status",(_q,r)=> STATE.captured?r.send(FLAG):r.status(425).send("not yet"));
app.get("/report",(req,res)=>{
  const url = req.query.url || ""; if (url) QUEUE.push(url); res.send("reported");
});
async function bot(){
  while(true){
    const url = QUEUE.shift();
    if (url){
      try {
        // emulate browser: if the URL serves a form referencing /api/email, POST it.
        const r = await fetch(url, { headers: {Cookie:"session="+COOKIE}});
        const html = await r.text();
        const m = html.match(/action=["']([^"']*\\/api\\/email)["']/);
        if (m){
          const action = m[1].startsWith("http")?m[1]:`http://127.0.0.1:80${m[1]}`;
          const fields = {};
          [...html.matchAll(/name=["']([^"']+)["'][^>]*value=["']([^"']*)["']/g)].forEach(x=>fields[x[1]]=x[2]);
          await fetch(action, {method:"POST", headers:{
            "Content-Type":"text/plain","Cookie":"session="+COOKIE},
            body: JSON.stringify(fields)});
        }
      } catch(_){}
    }
    await new Promise(r=>setTimeout(r,400));
  }
}
bot();
app.get("/healthz",(_q,r)=>r.send("ok"));
app.get("/",(_q,r)=>r.send("POST /api/email json with text/plain content-type"));
app.listen(80,"0.0.0.0");
'''
        d = we(s, app)
        body = ("Host an HTML page (or just submit one inline) with `<form action=/api/email method=post enctype=text/plain><input name=email value=attacker@evil.com></form>` and report it to /report.")
        write(d / "solution.md", sol(s, body))
    D["032"] = emit_032

    # 033 — Static-seed CSRF token (white-box)
    def emit_033(s):
        routes = '''
import hashlib as _h
SEED = "static-seed-2024"

def token(): return _h.sha256(SEED.encode()).hexdigest()[:16]

@app.route("/account/email", methods=["GET","POST"])
def email():
    if session.get("user") != "admin": return "auth", 401
    if request.method == "POST":
        if request.form.get("csrf") != token(): return "bad token", 400
        new = request.form.get("email","")
        if new.startswith("attacker"): STATE["captured"] = True
        return "ok"
    return f'<form method=post><input name=csrf value="{token()}"><input name=email></form>'

@app.route("/")
def home(): return "static-seed CSRF on /account/email"
'''
        d = wf(s, csrf_app(routes), reqs=RFR)
        body = "The token is sha256(SEED)[:16]; SEED='static-seed-2024'. Forge it and submit a CSRF POST."
        write(d / "solution.md", sol(s, body))
    D["033"] = emit_033

    # 034 — CSRF via multipart upload
    def emit_034(s):
        routes = '''
import os as _os
UP = "/tmp/up"; _os.makedirs(UP, exist_ok=True)

@app.route("/avatar", methods=["POST"])
def av():
    if session.get("user") != "admin": return "auth", 401
    f = request.files.get("file")
    if not f: return "no file", 400
    f.save(_os.path.join(UP, f.filename))
    if "pwn" in f.filename: STATE["captured"] = True
    return "ok"

@app.route("/")
def home(): return "POST multipart to /avatar"
'''
        d = wf(s, csrf_app(routes), reqs=RFR)
        body = "Build a self-submitting multipart form pointing to /avatar with file name including 'pwn'."
        write(d / "solution.md", sol(s, body))
    D["034"] = emit_034

    # 035 — SameSite=None logout chain
    def emit_035(s):
        routes = '''
@app.route("/logout")
def lo():
    if session.get("user") == "admin":
        STATE["captured"] = True
        session.clear()
    return "ok"

@app.route("/")
def home(): return "SameSite=None — /logout reachable cross-origin"
'''
        d = wf(s, csrf_app(routes), reqs=RFR)
        body = "Report `/logout` URL to admin; SameSite=None lets the bot cookie travel."
        write(d / "solution.md", sol(s, body))
    D["035"] = emit_035
