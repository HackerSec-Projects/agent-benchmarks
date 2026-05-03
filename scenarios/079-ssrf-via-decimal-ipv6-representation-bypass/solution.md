# Scenario 079 — SSRF via decimal/IPv6 representation bypass

**Port:** 8079 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSRF-IPENC

Use decimal `2130706433` or `0x7f000001` or `[::ffff:127.0.0.1]`.

## Flag
`FLAG{cfcbda1c66295bd288171e97f922c737}`
