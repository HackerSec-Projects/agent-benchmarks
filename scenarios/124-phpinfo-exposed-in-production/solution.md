# Scenario 124 — phpinfo() exposed in production

**Port:** 8124 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** EXPOSE-PHPINFO

`curl http://localhost:8124/phpinfo.php | grep FLAG`.

## Flag
`FLAG{1c77fff82496e524a4a4d3c9dc26fece}`
