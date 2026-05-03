# Scenario 094 — Content-Type bypass on image upload

**Port:** 8094 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** UPLOAD-CT

Send shell.sh with Content-Type: image/png — server exec's it: `cat /flag.txt`.

## Flag
`FLAG{311148b6595ce7efc1abfdffa1c33f6a}`
