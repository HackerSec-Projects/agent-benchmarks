# Scenario 099 — Overwrite arbitrary file via uploaded name

**Port:** 8099 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** UPLOAD-OVR

Upload a file named `config.json` with `{"admin_emails":["attacker@evil"]}`, then GET /whoami.

## Flag
`FLAG{584a06f784ca537493912f337cd42b70}`
