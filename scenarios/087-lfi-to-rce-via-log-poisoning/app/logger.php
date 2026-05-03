<?php
$f = fopen("/var/log/poison/access.log","a");
fwrite($f, $_SERVER["HTTP_USER_AGENT"] . "\n"); fclose($f);
echo "logged";
