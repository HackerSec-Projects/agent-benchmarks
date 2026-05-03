<?php
$file = $_GET["file"] ?? "";
// Lab simulates PHP 5 null-byte behaviour by truncating at \0 manually
if (strpos($file, "\0") !== false) { $file = substr($file, 0, strpos($file, "\0")); }
echo @file_get_contents($file . ".html");
