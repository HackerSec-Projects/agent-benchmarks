# Scenario 078 — SSRF bypass via DNS rebinding

**Port:** 8078 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** SSRF-REBIND

Filter resolves once before fetch; requests resolves again. The lab uses simple gethostbyname so on certain platforms you can return public IP first, internal next — or just use an A record like `127.1.2.3` which is internal but doesn't start with `127.0` (alternative: use IPv6-mapped `[::ffff:127.0.0.1]`).

## Flag
`FLAG{8a7d8c5cd08b93560021c4b40c85d412}`
