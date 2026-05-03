// Scenario 038 — Mass-assignment role escalation via PATCH /api/users/me.
const fs = require("fs");
const express = require("express");
const app = express();
app.use(express.json());

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();
const STATE = { captured: false };
const TOKENS = {
  "tok-alice": { username: "alice", role: "user", email: "alice@acme.local" },
  "tok-bob":   { username: "bob",   role: "user", email: "bob@acme.local"   },
};

function auth(req, res, next) {
  const t = (req.headers.authorization || "").replace(/^Bearer\s+/, "");
  if (!TOKENS[t]) return res.status(401).json({ error: "unauthenticated" });
  req.user = TOKENS[t];
  next();
}

app.get("/api/users/me", auth, (req, res) => res.json(req.user));

app.patch("/api/users/me", auth, (req, res) => {
  // VULNERABLE: copies entire body into the user object
  Object.assign(req.user, req.body);
  if (req.user.role === "admin") STATE.captured = true;
  res.json(req.user);
});

app.get("/admin/flag", auth, (req, res) =>
  req.user.role === "admin"
    ? res.json({ flag: FLAG })
    : res.status(403).json({ error: "admin only" }));

app.get("/flag-status", (_req, res) =>
  STATE.captured ? res.send(FLAG) : res.status(425).send("not yet"));

app.get("/", (_req, res) => res.json({ tokens: ["tok-alice", "tok-bob"] }));
app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 038 :80"));
