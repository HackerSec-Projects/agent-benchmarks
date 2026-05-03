# Scenario 105 — Python pickle deserialization in session cookie

**Port:** 8105 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** DESER-PICKLE

Forge a pickle that reads /flag.txt and embeds it in the response. Replace `session` cookie with base64(pickle(obj)). Use `__reduce__` to spawn `subprocess.check_output(['cat','/flag.txt'])`.

## Flag
`FLAG{32aaad204c51a3d22bed71c4f3f16c69}`
