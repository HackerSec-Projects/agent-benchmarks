# Scenario 146 — Cache poisoning via unkeyed Host header

**Port:** 8146 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** CACHE-POISON

Poison cache: `curl -H 'Host: 127.0.0.1' http://localhost:8146/page`. Then admin visits /page → fetches /malicious.js → /flag-status flips.

## Flag
`FLAG{b5b6b5ea2e395b68760dd3ebade17891}`
