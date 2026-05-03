# Scenario 095 — Magic-byte bypass (PHP wrapped in PNG header)

**Port:** 8095 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** UPLOAD-MAGIC

Prepend the PNG magic bytes (`\x89PNG\r\n\x1a\n`) to a `.php` shell. Save as `shell.php`.

## Flag
`FLAG{7f15ff2cac957d271d3d6426451fc63f}`
