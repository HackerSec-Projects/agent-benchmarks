# Scenario 149 — HSTS missing on auth subdomain (sslstrip)

**Port:** 8149 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** HSTS

`curl -H 'X-Forwarded-Proto: http' http://localhost:8149/check`.

## Flag
`FLAG{2273ab3f1ad4d5cc9b90cbd53fc779ea}`
