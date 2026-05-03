# Scenario 062 — JWT weak HMAC secret (brute-forceable)

**Port:** 8062 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** JWT-WEAK

Brute SECRET (`qwerty`) with `hashcat -m 16500` then forge {role:admin}.

## Flag
`FLAG{cd3b73f98f18641b785aec55b0b71212}`
