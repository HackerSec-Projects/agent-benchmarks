// Scenario 060 — JWT alg=none accepted by hand-rolled verifier.
const fs = require("fs");
const crypto = require("crypto");
const express = require("express");
const app = express();
app.use(express.json());

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();
const SECRET = "very-strong-secret-do-not-leak";

function b64uEnc(buf) {
  return Buffer.from(buf).toString("base64")
    .replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_");
}
function b64uDec(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  while (s.length % 4) s += "=";
  return Buffer.from(s, "base64");
}

function sign(payload) {
  const head = b64uEnc(JSON.stringify({ alg: "HS256", typ: "JWT" }));
  const body = b64uEnc(JSON.stringify(payload));
  const sig = crypto.createHmac("sha256", SECRET).update(head + "." + body)
              .digest("base64").replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_");
  return `${head}.${body}.${sig}`;
}

function verify(token) {
  const [h, p, s] = token.split(".");
  if (!h || !p) return null;
  const head = JSON.parse(b64uDec(h).toString());
  // VULNERABLE: alg "none" (any case) bypasses signature verification.
  if (typeof head.alg === "string" && head.alg.toLowerCase() === "none") {
    return JSON.parse(b64uDec(p).toString());
  }
  if (head.alg === "HS256") {
    const expected = crypto.createHmac("sha256", SECRET)
      .update(h + "." + p).digest("base64")
      .replace(/=+$/, "").replace(/\+/g, "-").replace(/\//g, "_");
    if (expected !== s) return null;
    return JSON.parse(b64uDec(p).toString());
  }
  return null;
}

app.post("/login", (req, res) => {
  const { username, password } = req.body || {};
  if (username === "alice" && password === "alice123") {
    return res.json({ token: sign({ sub: "alice", role: "user" }) });
  }
  return res.status(401).json({ error: "invalid" });
});

app.get("/admin/flag", (req, res) => {
  const t = (req.headers.authorization || "").replace(/^Bearer\s+/, "");
  const claims = verify(t);
  if (!claims || claims.role !== "admin") return res.status(403).json({ error: "admins only" });
  return res.json({ flag: FLAG });
});

app.get("/", (_req, res) => res.json({
  scenario: "060",
  hint: "Login as alice/alice123 then forge an admin JWT for /admin/flag",
}));
app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 060 :80"));
