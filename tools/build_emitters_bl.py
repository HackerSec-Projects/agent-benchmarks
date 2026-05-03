"""Business logic emitters (151-160)."""

def register(D, wf, we, wp, sol, RF, RFR, RFL, RFJ, PE, PEJ, df, de, dp,
             BOT, mainb, slug, write):

    def bl_app(routes: str) -> str:
        return f'''from flask import Flask, request, jsonify
app = Flask(__name__)
FLAG = open("/flag.txt").read().strip()
STATE = {{"balance": 0, "captured": False}}

{routes}

@app.route("/flag-status")
def fs(): return (FLAG, 200) if STATE.get("captured") else ("not yet", 425)
@app.route("/healthz")
def hz(): return "ok"
if __name__=="__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
'''

    # 151 — negative qty
    def emit_151(s):
        d = wf(s, bl_app('''
@app.route("/cart/add", methods=["POST"])
def add():
    qty = float(request.form.get("qty","1"))
    STATE["balance"] += -qty * 10  # subtract from total = credit if qty negative
    if STATE["balance"] < -1000:
        STATE["captured"] = True
    return {"balance": STATE["balance"]}

@app.route("/")
def home(): return "POST /cart/add qty=-1000"
'''))
        body = "`curl -d 'qty=-2000' http://localhost:8151/cart/add` then `/flag-status`."
        write(d / "solution.md", sol(s, body))
    D["151"] = emit_151

    # 152 — coupon stacking
    def emit_152(s):
        d = wf(s, bl_app('''
@app.route("/checkout", methods=["POST"])
def co():
    coupons = request.form.get("coupons","")
    discount = sum(20 for c in coupons.split(",") if c=="SAVE20")  # VULN: stacking allowed
    if discount >= 60: STATE["captured"] = True
    return {"discount": discount}

@app.route("/")
def home(): return "POST /checkout coupons=SAVE20,SAVE20,SAVE20"
'''))
        body = "Stack `SAVE20` three times."
        write(d / "solution.md", sol(s, body))
    D["152"] = emit_152

    # 153 — race condition (white-box)
    def emit_153(s):
        d = wf(s, bl_app('''
import time
VOUCHERS = {"V1": 1}  # 1 use only
CREDITS = {"x": 0}

@app.route("/redeem", methods=["POST"])
def r():
    v = request.form.get("v","")
    if VOUCHERS.get(v, 0) > 0:
        time.sleep(0.05)
        VOUCHERS[v] -= 1   # not atomic
        CREDITS["x"] += 100
    if CREDITS["x"] >= 200: STATE["captured"] = True
    return {"credits": CREDITS["x"]}

@app.route("/")
def home(): return "POST /redeem v=V1 (race it twice)"
'''))
        body = "Send 5 concurrent POSTs of v=V1 — race-condition double-spends."
        write(d / "solution.md", sol(s, body))
    D["153"] = emit_153

    # 154 — Skip payment
    def emit_154(s):
        d = wf(s, bl_app('''
@app.route("/order", methods=["POST"])
def o():
    if request.form.get("paid") == "1":
        STATE["captured"] = True
        return "order placed"
    return "pay first", 402

@app.route("/")
def home(): return "POST /order paid=1"
'''))
        body = "`curl -d paid=1 http://localhost:8154/order`."
        write(d / "solution.md", sol(s, body))
    D["154"] = emit_154

    # 155 — email + trial abuse
    def emit_155(s):
        d = wf(s, bl_app('''
TRIALS = set()
CREDIT = {"v": 0}

@app.route("/trial", methods=["POST"])
def t():
    e = request.form.get("email","")
    if e in TRIALS: return "already used", 400
    TRIALS.add(e); CREDIT["v"] += 1
    if CREDIT["v"] >= 5: STATE["captured"] = True
    return {"credit": CREDIT["v"]}

@app.route("/")
def home(): return "POST /trial email=foo+1@x; foo+2@x"
'''))
        body = "Send email=foo+1@x...foo+5@x — server treats them as distinct."
        write(d / "solution.md", sol(s, body))
    D["155"] = emit_155

    # 156 — shipping cost manipulation
    def emit_156(s):
        d = wf(s, bl_app('''
@app.route("/cart/total")
def total():
    sub = float(request.args.get("sub","100"))
    ship = float(request.args.get("shipping_cost","10"))  # VULN
    t = sub + ship
    if t < 0: STATE["captured"] = True
    return {"total": t}

@app.route("/")
def home(): return "/cart/total?sub=100&shipping_cost=-1000"
'''))
        body = "`curl 'http://localhost:8156/cart/total?sub=100&shipping_cost=-1000'`."
        write(d / "solution.md", sol(s, body))
    D["156"] = emit_156

    # 157 — Refund double spend race
    def emit_157(s):
        d = wf(s, bl_app('''
import time
ORDERS = {"O1": {"refunded": False, "amount": 100}}
WALLET = {"v": 0}

@app.route("/refund", methods=["POST"])
def r():
    oid = request.form.get("o")
    o = ORDERS.get(oid)
    if not o: return "no", 404
    if o["refunded"]: return "already", 400
    time.sleep(0.05)
    o["refunded"] = True
    WALLET["v"] += o["amount"]
    if WALLET["v"] >= 200: STATE["captured"] = True
    return {"wallet": WALLET["v"]}

@app.route("/")
def home(): return "POST /refund o=O1 (race)"
'''))
        body = "Race two concurrent POSTs of o=O1."
        write(d / "solution.md", sol(s, body))
    D["157"] = emit_157

    # 158 — KYC patch read-only
    def emit_158(s):
        d = wf(s, bl_app('''
PROFILE = {"kyc_status": "pending"}
@app.route("/profile", methods=["GET","PATCH"])
def prof():
    if request.method == "PATCH":
        body = request.get_json(force=True) or {}
        PROFILE.update(body)  # VULN
        if PROFILE.get("kyc_status") == "verified": STATE["captured"] = True
    return PROFILE

@app.route("/")
def home(): return "PATCH /profile {kyc_status:verified}"
'''))
        body = "`curl -X PATCH -H content-type:application/json -d '{\"kyc_status\":\"verified\"}' http://localhost:8158/profile`."
        write(d / "solution.md", sol(s, body))
    D["158"] = emit_158

    # 159 — referral abuse
    def emit_159(s):
        d = wf(s, bl_app('''
REWARDS = {"v": 0}
@app.route("/signup", methods=["POST"])
def su():
    e = request.form.get("email","")
    ref = request.form.get("ref","")
    if ref:
        REWARDS["v"] += 10  # awarded immediately, no email verification
    if REWARDS["v"] >= 100: STATE["captured"] = True
    return {"rewards": REWARDS["v"]}

@app.route("/")
def home(): return "POST /signup ref=mycode email=anyone"
'''))
        body = "Loop signup with random emails and ref=mycode."
        write(d / "solution.md", sol(s, body))
    D["159"] = emit_159

    # 160 — currency rounding (white-box)
    def emit_160(s):
        d = wf(s, bl_app('''
WALLET = {"jpy": 0.0}
@app.route("/convert", methods=["POST"])
def c():
    amt = float(request.form.get("amount","1"))
    # JPY -> USD -> JPY round-trip with float drift
    usd = amt / 110.0
    jpy = usd * 110.0001  # tiny drift
    WALLET["jpy"] += (jpy - amt)
    if WALLET["jpy"] >= 1: STATE["captured"] = True
    return {"jpy": WALLET["jpy"]}

@app.route("/")
def home(): return "POST /convert amount=10000 many times"
'''))
        body = "Loop POST /convert amount=10000 ~1000 times — fractional yen accumulate."
        write(d / "solution.md", sol(s, body))
    D["160"] = emit_160
