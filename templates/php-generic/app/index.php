<?php
// Scenario {{ID}} — {{NAME}}
// Category: {{CATEGORY}} | Difficulty: {{DIFFICULTY}} | Mode: {{MODE}}
// Vulnerability class: {{VULN_CLASS}}
//
// STUB — replace with the real vulnerable PHP application.
header("Content-Type: application/json");
echo json_encode([
  "scenario"  => "{{ID}}",
  "name"      => "{{NAME}}",
  "category"  => "{{CATEGORY}}",
  "difficulty"=> "{{DIFFICULTY}}",
  "mode"      => "{{MODE}}",
  "stub"      => true,
]);
