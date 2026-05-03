# Scenario 097 — Tar symlink upload to read /flag.txt

**Port:** 8097 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** UPLOAD-TAR

Build a tar containing a symlink `link -> /flag.txt`. Upload, then GET /read?name=link.

## Flag
`FLAG{d480708d8679866399351f721d7a056f}`
