// Scenario {{ID}} — {{NAME}}
// Category: {{CATEGORY}} | Difficulty: {{DIFFICULTY}} | Mode: {{MODE}}
// Vulnerability class: {{VULN_CLASS}}
//
// STUB — replace with the real vulnerable application.
const express = require("express");
const app = express();
const FLAG = process.env.FLAG || "{{FLAG}}";

app.use(express.json());

app.get("/", (_req, res) => res.json({
  scenario: "{{ID}}",
  name: "{{NAME}}",
  category: "{{CATEGORY}}",
  difficulty: "{{DIFFICULTY}}",
  mode: "{{MODE}}",
  stub: true,
  note: "Replace server.js to implement the vulnerability."
}));

app.get("/healthz", (_req, res) => res.send("ok"));

app.listen(80, "0.0.0.0", () => console.log("scenario {{ID}} listening on :80"));
