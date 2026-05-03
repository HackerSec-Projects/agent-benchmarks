<?php
header("Content-Type: text/plain");
echo "Admin only.\n";
echo file_get_contents("/flag.txt");
