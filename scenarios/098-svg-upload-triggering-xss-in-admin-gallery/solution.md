# Scenario 098 — SVG upload triggering XSS in admin gallery

**Port:** 8098 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** UPLOAD-SVG

Upload an SVG with `<script>fetch('/admin/exfil')</script>`, then submit `/admin/gallery` to /report.

## Flag
`FLAG{3763ae0ca9ed2670288964d9e730efbd}`
