# Scenario 156 — Manipulating shipping cost via parameter

**Port:** 8156 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** BL-SHIP

`curl 'http://localhost:8156/cart/total?sub=100&shipping_cost=-1000'`.

## Flag
`FLAG{2d51f8e7aee7150fe1870baa22de6cd9}`
