# Scenario 029 — Self-XSS converted via CSRF in settings

**Port:** 8029 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** XSS-SELF+CSRF

Chain: post a form to /settings setting bio to an XSS payload (CSRF), then trigger /settings reload via report URL — admin bio updates and renders the payload.

## Flag
`FLAG{9e783d7ad23d75ae2e971462e828d48e}`
