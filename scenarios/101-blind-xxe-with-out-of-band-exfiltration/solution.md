# Scenario 101 — Blind XXE with out-of-band exfiltration

**Port:** 8101 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** XXE-OOB

Send DTD with parameter entity that loads /flag.txt then exfils via OOB to http://127.0.0.1:9001/flag/<contents>. After it fires, GET /oob/buffer returns the flag.

## Flag
`FLAG{8626738cb66d698e4d2f37e55999de5c}`
