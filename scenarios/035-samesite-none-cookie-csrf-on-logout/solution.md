# Scenario 035 — SameSite=None cookie + CSRF on logout

**Port:** 8035 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** CSRF-SAMESITE

Report `/logout` URL to admin; SameSite=None lets the bot cookie travel.

## Flag
`FLAG{e55ca3889b061450a368cb8b77b54527}`
