# Scenario 054 — Reset token reusable after password set

**Port:** 8054 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** AUTH-RESET-REUSE

Get token from /leak, then submit /reset/confirm twice — the second call still succeeds.

## Flag
`FLAG{b29005419d63f248f5f46ebc9b537890}`
