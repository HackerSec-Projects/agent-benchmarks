# Scenario 192 — ReDoS exhausts thread; race-window opens unauth admin

**Port:** 8192 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** DOS-REDOS

Send long X-ID, then GET /break (lab simulates the race) then /admin/flag.

## Flag
`FLAG{c7d9e088d6abf96e774f3e8687c75334}`
