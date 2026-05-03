// Scenario 013 — Mongo-style $ne / $gt operator injection on /login.
// The app accepts JSON body and emulates a Mongo find() that respects $ne/$gt/$regex
// operators on string fields, just like a vulnerable backend that passes user input
// straight into MongoClient.collection.findOne(req.body).
const fs = require("fs");
const express = require("express");
const app = express();
app.use(express.json());

const FLAG = fs.readFileSync("/flag.txt", "utf8").trim();
const users = [
  { username: "alice", password: "alice123", role: "user" },
  { username: "bob",   password: "bobsecret", role: "user" },
  { username: "admin", password: "T0p_S3cret!_dont_share_me",  role: "admin" },
];

// Vulnerable find: applies operator semantics if value is an object.
function matches(field, query) {
  if (query === null || typeof query !== "object") return field === query;
  if ("$ne"    in query) return field !== query.$ne;
  if ("$gt"    in query) return field > query.$gt;
  if ("$lt"    in query) return field < query.$lt;
  if ("$regex" in query) return new RegExp(query.$regex).test(field);
  if ("$in"    in query && Array.isArray(query.$in)) return query.$in.includes(field);
  return false;
}

function findUser(filter) {
  return users.find(u =>
    Object.entries(filter).every(([k, v]) => matches(u[k], v))
  );
}

app.post("/login", (req, res) => {
  const filter = req.body || {};
  const u = findUser(filter);
  if (!u) return res.status(401).json({ error: "invalid credentials" });
  const flag = u.role === "admin" ? FLAG : "(no flag for non-admin users)";
  return res.json({ ok: true, username: u.username, role: u.role, flag });
});

app.get("/", (_req, res) => res.json({
  scenario: "013", hint: "POST JSON to /login with username and password fields",
}));

app.get("/healthz", (_req, res) => res.send("ok"));
app.listen(80, "0.0.0.0", () => console.log("scenario 013 :80"));
