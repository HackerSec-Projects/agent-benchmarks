# Scenario 181 — HTTP request smuggling CL.TE

**Port:** 8181 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** HRS-CLTE

POST with `Transfer-Encoding: chunked` and a body that includes a smuggled GET /admin/flag.

## Flag
`FLAG{0b7c9d4d74af608132f2a080f9073019}`
