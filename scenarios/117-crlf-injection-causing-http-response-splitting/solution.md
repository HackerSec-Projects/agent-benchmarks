# Scenario 117 — CRLF injection causing HTTP response splitting

**Port:** 8117 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** CRLF

Smuggle a second response by injecting CRLFs in `to`. Or use it to set Set-Cookie / spoof headers; for the lab, just call `/admin/exfil`.

## Flag
`FLAG{f15b27cc1f10f4bccb67b3c03665cd79}`
