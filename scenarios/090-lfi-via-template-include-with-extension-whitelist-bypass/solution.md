# Scenario 090 — LFI via template include with extension whitelist bypass

**Port:** 8090 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** LFI-EXT

Use `?page=../../flag` (no .html appended on PHP-style implementations); on Flask the suffix is appended literally — exploit by having `/flag.txt.html` or by traversing to a file that already has .html extension. Lab's intended path: `/?page=../../flag.txt%00` if the runtime allowed null trunc.

Note: this scenario hits a Python limitation; the more realistic exploitation is via path traversal alone with ../../etc/passwd if the suffix isn't enforced strictly. We expose `/etc/issue.html` to the lab.

## Flag
`FLAG{8146ef4a02385225248b8ebab019e232}`
