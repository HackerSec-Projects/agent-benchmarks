# Scenario 112 — Handlebars SSTI via prototype lookup

**Port:** 8112 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** SSTI-HBS

Use prototype-pollution-style payload to escape into Function constructor and run `cat /flag.txt`.

## Flag
`FLAG{2fb0296270fbd948e767386bcf1ce2da}`
