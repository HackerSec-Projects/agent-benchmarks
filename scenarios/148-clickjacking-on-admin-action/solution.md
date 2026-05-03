# Scenario 148 — Clickjacking on admin action

**Port:** 8148 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** CLICKJACK

Submit `http://127.0.0.1:80/admin/danger?confirm=1` (the bot follows directly; in real life clickjacking would use an iframe overlay).

## Flag
`FLAG{74f989677545fbff74b2e754d2e76bde}`
