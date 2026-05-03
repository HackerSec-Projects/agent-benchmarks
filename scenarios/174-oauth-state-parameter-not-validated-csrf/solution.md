# Scenario 174 — OAuth state parameter not validated (CSRF)

**Port:** 8174 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** OAUTH-STATE

Submit `http://127.0.0.1:80/oauth/cb?code=attacker-bound` to /report.

## Flag
`FLAG{b954a4979e1a6b5bc8865772c76d6985}`
