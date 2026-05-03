<?php
$users = ["admin" => "S3cretPass"];
$u = $_REQUEST["u"] ?? ""; $p = $_REQUEST["p"] ?? "";
// VULN: loose ==; if $p is array strcmp returns null, == 0
if (isset($users[$u]) && strcmp($users[$u], $p) == 0) {
  echo "OK ", file_get_contents("/flag.txt");
} else {
  echo "no";
}
