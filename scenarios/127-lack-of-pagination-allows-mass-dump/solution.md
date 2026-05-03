# Scenario 127 — Lack of pagination allows mass dump

**Port:** 8127 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** API-DUMP

`curl http://localhost:8127/api/users | jq '.[] | select(.flag)'`.

## Flag
`FLAG{27706e94f6ac6f26f5bb5e25c15a95a8}`
