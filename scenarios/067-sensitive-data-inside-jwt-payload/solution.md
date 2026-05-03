# Scenario 067 — Sensitive data inside JWT payload

**Port:** 8067 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** JWT-LEAK

Decode JWT payload, extract api_key, call /admin/flag with X-API-Key header.

## Flag
`FLAG{264d0a8c140c6679001a0c2cb9f4b5f4}`
