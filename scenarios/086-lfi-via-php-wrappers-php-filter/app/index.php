<?php
// Scenario 086 — LFI via php:// wrapper.
// VULNERABLE: include() with user input.
$page = isset($_GET['page']) ? $_GET['page'] : 'home';
echo "<h1>Acme CMS</h1>";
echo '<a href="?page=home">home</a> | <a href="?page=about">about</a>';
echo "<hr>";
@include($page . ".php");
