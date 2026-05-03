# Scenario 076 — Blind SSRF detected via DNS callback

**Port:** 8076 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SSRF-BLIND

Trigger SSRF to a hostname under callback.acme.lab. After it resolves, /dns/hits returns the flag.

## Flag
`FLAG{9eec99ee6961cc077d09a842b394dbeb}`
