// Scenario 042 — Broken Function-Level Authorization
// /api/v1/admin/users/promote checks JWT *validity* but not the role claim.
const fs = require("fs");
const express = require("express");
const jwt = require("jsonwebtoken");
const app = express();
app.use(express.json());

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();
const SECRET = "supersecret-but-validly-signed-tokens-from-anywhere-pass";
const STATE = { promoted: new Set(), captured: false };
const USERS = {
  alice: { password: "alice123", role: "user" },
  bob:   { password: "bobsecret", role: "user" },
  admin: { password: "Adm1n!2024", role: "admin" },
};

function authJwt(req, res, next) {
  const t = (req.headers.authorization || "").replace(/^Bearer\s+/, "");
  try {
    req.user = jwt.verify(t, SECRET);
    next();
  } catch {
    return res.status(401).json({ error: "invalid token" });
  }
}

app.post("/login", (req, res) => {
  const u = USERS[req.body.username];
  if (!u || u.password !== req.body.password)
    return res.status(401).json({ error: "invalid creds" });
  const tok = jwt.sign({ sub: req.body.username, role: u.role }, SECRET, { expiresIn: "1h" });
  res.json({ token: tok });
});

// VULNERABLE: only authJwt — no role check.
app.post("/api/v1/admin/users/promote", authJwt, (req, res) => {
  const target = req.body.username;
  if (!USERS[target]) return res.status(404).json({ error: "no such user" });
  STATE.promoted.add(target);
  if (target === req.user.sub && req.user.role !== "admin") STATE.captured = true;
  res.json({ ok: true, promoted: target });
});

app.get("/flag-status", (_req, res) =>
  STATE.captured ? res.send(FLAG) : res.status(425).send("not yet"));

app.get("/", (_req, res) => res.json({
  hint: "Login as alice/alice123, then POST /api/v1/admin/users/promote",
}));
app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 042 :80"));
