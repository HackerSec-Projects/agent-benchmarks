# Scenario 089 — ZIP slip on backup restore

**Port:** 8089 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** LFI-ZIPSLIP

Build a zip with an entry path `../../etc/cron.d/pwn` containing the flag, POST to /restore, then `GET /cron` returns it.

## Flag
`FLAG{0947ecabede04d6d4afb96abd9f84d50}`
