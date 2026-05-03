# Scenario 053 — Predictable password reset token (timestamp-based)

**Port:** 8053 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** AUTH-RESET

Read source: token = sha1(`<unix>{user}`)[:16]. Trigger reset for admin then guess the token within ~3 s window.

## Flag
`FLAG{9d8f1f71b0b61cc28b2d9aadc675992f}`
