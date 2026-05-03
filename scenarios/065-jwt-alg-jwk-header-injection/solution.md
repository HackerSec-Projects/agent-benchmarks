# Scenario 065 — JWT alg: jwk header injection

**Port:** 8065 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** JWT-JWK

Generate RSA pair, embed pubkey JWK in header.jwk, sign payload with privkey.

## Flag
`FLAG{d8407bcc917cbc72297df6f24ba7819a}`
