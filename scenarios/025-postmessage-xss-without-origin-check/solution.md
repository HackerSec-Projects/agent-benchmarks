# Scenario 025 — postMessage XSS without origin check

**Port:** 8025 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** XSS-PM

Host an attacker page that opens / and posts `<img src=x onerror=fetch('/admin/exfil')>`.
(For the lab, simply submit a URL whose body contains the malicious script tag.)

## Flag
`FLAG{41c8c0b8816fa80e979c42d852f4f639}`
