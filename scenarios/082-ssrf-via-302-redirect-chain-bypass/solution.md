# Scenario 082 — SSRF via 302 redirect chain bypass

**Port:** 8082 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSRF-302

`curl 'http://localhost:8082/preview?url=http://localhost:80/r'` — wait the localhost is also blocked. Use a hostname that resolves to itself but bypasses the substring filter, e.g. `http://acme.lab.example/r` if you can host a redirector. Lab's built-in redirect is at /r; use a hostname that resolves to 127.0.0.1 but not literal `127.`/`localhost`.

## Flag
`FLAG{81bc7b6c75a08b7c9e00fcb4570f7bbf}`
