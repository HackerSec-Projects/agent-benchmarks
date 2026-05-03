# Scenario 191 — XML billion-laughs DoS triggers fallback dump

**Port:** 8191 · **Difficulty:** hard · **Mode:** black-box · **Vuln:** DOS-XML

POST a small billion-laughs XML; lxml's resolveEntities defaults block expansion → raises an exception → panic handler echoes FLAG.

## Flag
`FLAG{5949ab49ac20a94193c454ade3b65cff}`
