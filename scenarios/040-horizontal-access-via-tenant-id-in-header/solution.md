# Scenario 040 — Horizontal access via tenant_id in header

**Port:** 8040 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** TENANT-ISO

`curl -H 'X-Tenant-ID: globex' http://localhost:8040/api/data`.

## Flag
`FLAG{c70936c09f981442b109b8bc151e37da}`
