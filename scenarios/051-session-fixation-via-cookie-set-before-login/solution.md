# Scenario 051 — Session fixation via cookie set before login

**Port:** 8051 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SESS-FIX

Browser bot logs in as admin if redirected to a URL with a Set-Cookie. Provide a URL that pre-sets a known session cookie via meta-refresh; once admin posts to /login, your fixed sid becomes admin. Hit `/admin/exfil` with that sid.

## Flag
`FLAG{a06fa8a88705e23edfa65cb90e7e8f9b}`
