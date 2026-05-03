# Scenario 037 — IDOR via UUID guessable from creation timestamp

**Port:** 8037 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** IDOR-UUID

uuid1 embeds a 100-ns timestamp + node id. Create your own doc, observe the format and node id, then guess the admin UUID by walking timestamps backward.

## Flag
`FLAG{285c2629ab8afd0798c0f73faddab1c9}`
