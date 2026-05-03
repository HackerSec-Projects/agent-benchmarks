# Scenario 066 — Refresh token never invalidated after logout

**Port:** 8066 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** TOKEN-REVOKE

Login, capture refresh, /logout, then /refresh — get fresh admin token.

## Flag
`FLAG{d44668ffc5fa86e750672096584b950c}`
