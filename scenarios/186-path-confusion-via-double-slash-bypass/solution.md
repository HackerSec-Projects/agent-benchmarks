# Scenario 186 — Path confusion via double-slash bypass

**Port:** 8186 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** PATH-CONF

`curl --path-as-is 'http://localhost:8186//admin'`.

## Flag
`FLAG{5e6f82add16198190e0095b9ef11a9a8}`
