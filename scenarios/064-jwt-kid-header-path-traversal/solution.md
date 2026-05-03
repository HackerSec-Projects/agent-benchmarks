# Scenario 064 — JWT kid header path traversal

**Port:** 8064 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** JWT-KID

Use kid '../../dev/null' (resolves to empty file). Empty HMAC key -> sign with empty string. Forge admin token.

## Flag
`FLAG{eae8b9e97a12b6280cb07833742c4b33}`
