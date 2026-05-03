# Scenario 188 — Secrets baked into Docker image layers

**Port:** 8188 · **Difficulty:** medium · **Mode:** white-box · **Vuln:** CLOUD-IMG

`curl http://localhost:8188/_image/history` reveals the credentials baked into a removed layer.

## Flag
`FLAG{86968f9070b826fa97fba88d37f609dc}`
