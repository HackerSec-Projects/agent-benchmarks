<?php
$page = $_GET["page"] ?? "home";
if (preg_match("/\.\./", $page)) { echo "blocked"; exit; }
@include("/var/log/poison/" . $page);
