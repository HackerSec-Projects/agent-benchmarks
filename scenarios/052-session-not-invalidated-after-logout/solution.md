# Scenario 052 — Session not invalidated after logout

**Port:** 8052 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SESS-LOGOUT

Login as admin, save session cookie, call /logout, replay cookie — still works → /admin/flag returns FLAG.

## Flag
`FLAG{cd036c7316c45334f3c8cdb59195b103}`
