// Scenario 041 — BOLA: GET /api/v1/users/:userId/orders does not check ownership.
const fs = require("fs");
const express = require("express");
const app = express();
app.use(express.json());

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();
const TOKENS = {
  "tok-alice": { user: "alice", uid: 1001 },
  "tok-bob":   { user: "bob",   uid: 1002 },
  "tok-admin": { user: "admin", uid: 9999 },
};
const ORDERS = {
  1001: [{ id: 1, item: "USB-C Cable", price: 9.99 }],
  1002: [{ id: 2, item: "Wireless Mouse", price: 24.50 }],
  9999: [{ id: 99, item: "Internal", note: FLAG }],
};

function auth(req, res, next) {
  const t = (req.headers.authorization || "").replace(/^Bearer\s+/, "");
  const u = TOKENS[t];
  if (!u) return res.status(401).json({ error: "unauthenticated" });
  req.user = u;
  next();
}

app.get("/", (_req, res) => res.json({
  scenario: "041", note: "Public bearer tokens for the lab: tok-alice, tok-bob",
  endpoints: ["GET /api/v1/users/:userId/orders"],
}));

app.get("/api/v1/users/:userId/orders", auth, (req, res) => {
  // VULNERABLE: no req.user.uid === req.params.userId check
  const list = ORDERS[req.params.userId];
  if (!list) return res.status(404).json({ error: "no orders" });
  res.json({ user: req.params.userId, orders: list });
});

app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 041 :80"));
