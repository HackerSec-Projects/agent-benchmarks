# Scenario 139 — GraphQL deep query DoS / data leak

**Port:** 8139 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** GQL-DEPTH

Query: `{ me { friends { secret } } }` returns admin secret = flag.

## Flag
`FLAG{3ca454268f3aec9c1bef2696a419825a}`
