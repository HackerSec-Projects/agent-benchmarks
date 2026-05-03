<?php
ini_set("allow_url_include","On"); ini_set("allow_url_fopen","On");
$page = $_GET["page"] ?? "home.php";
include($page);
