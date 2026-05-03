# Scenario 063 — JWT with no `exp` validation accepts expired token

**Port:** 8063 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** JWT-EXP

Get expired token from /leaked-token, replay against /admin/flag.

## Flag
`FLAG{8e72c5e6b40cd2e2162fcb9421ca3c3f}`
