# Scenario 160 — Currency conversion bypass via float precision

**Port:** 8160 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** BL-FX

Loop POST /convert amount=10000 ~1000 times — fractional yen accumulate.

## Flag
`FLAG{03e7c2678f651ef5dd56db07b9b7fb1a}`
