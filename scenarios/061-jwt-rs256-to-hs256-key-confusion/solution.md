# Scenario 061 — JWT RS256 to HS256 key confusion

**Port:** 8061 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** JWT-CONFUSION

Fetch PEM from /jwks.json. Re-sign payload with HS256 using PEM as the secret string.

## Flag
`FLAG{041fb2e36ce00d1c67c3b5265c3c781d}`
