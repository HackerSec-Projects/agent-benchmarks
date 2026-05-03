# Scenario 143 — Open redirect via ?next=

**Port:** 8143 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** OPEN-REDIR

Submit `http://127.0.0.1:80/login?next=http://evil.attacker/cb` to /report.

## Flag
`FLAG{bebd471a82ae14ccb0f221db66bb0122}`
