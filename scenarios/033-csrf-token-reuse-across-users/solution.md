# Scenario 033 — CSRF token reuse across users

**Port:** 8033 · **Difficulty:** medium · **Mode:** white-box · **Vuln:** CSRF-TOKEN

The token is sha256(SEED)[:16]; SEED='static-seed-2024'. Forge it and submit a CSRF POST.

## Flag
`FLAG{ddadd0bedbe8bcc23e3264e0be42de79}`
