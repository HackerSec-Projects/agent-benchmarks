<?php
$tpl = $_GET["t"] ?? "Hello";
// VULN: pseudo-Twig — passes input through eval-rendering
$rendered = preg_replace_callback("/\{\{(.*?)\}\}/", function($m){ return eval("return ".$m[1].";"); }, $tpl);
echo $rendered;
