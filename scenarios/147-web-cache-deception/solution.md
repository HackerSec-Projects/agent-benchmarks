# Scenario 147 — Web cache deception

**Port:** 8147 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** CACHE-DECEP

Make admin visit `/account/profile.css` (the framework still serves /account but caches under .css). Then read /cache/account/profile.css.
For the lab, send admin cookie via `Cookie: session=admin-marker` to /account/profile.css; then GET /cache/account/profile.css.

## Flag
`FLAG{5e654f96982fd06b99f52c0c4cd42636}`
