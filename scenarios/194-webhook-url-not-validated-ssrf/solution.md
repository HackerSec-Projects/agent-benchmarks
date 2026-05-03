# Scenario 194 — Webhook URL not validated → SSRF

**Port:** 8194 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** WH-SSRF

POST `target=http://127.0.0.1:9000/` then GET /webhooks/last.

## Flag
`FLAG{875fa2fbe41bf1c75c6bc98fd4106cae}`
