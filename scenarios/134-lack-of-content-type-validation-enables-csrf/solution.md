# Scenario 134 — Lack of Content-Type validation enables CSRF

**Port:** 8134 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** API-CT

Form with enctype=text/plain reaches /api/email cross-origin (no preflight).

## Flag
`FLAG{935d16baf5f4d556de1c5ac45a57504c}`
