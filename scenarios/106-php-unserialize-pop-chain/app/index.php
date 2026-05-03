<?php
class FileWriter {
  public $path; public $content;
  public function __destruct(){ file_put_contents($this->path, $this->content); }
}
$cookie = $_COOKIE["session"] ?? "";
if ($cookie) { @unserialize(base64_decode($cookie)); }
if (isset($_GET["dump"])) { echo file_get_contents("/var/www/html/uploads/out.txt"); }
echo "session: $cookie";
