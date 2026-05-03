<?php
if ($_SERVER["REQUEST_METHOD"]==="POST") {
  $f=$_FILES["file"];
  $info = finfo_open(FILEINFO_MIME_TYPE);
  if (finfo_file($info, $f["tmp_name"]) !== "image/png") { echo "must be png"; exit; }
  $name = basename($f["name"]);
  move_uploaded_file($f["tmp_name"], __DIR__."/uploads/".$name);
  echo "/uploads/".$name; exit;
}
?>
<form method=post enctype=multipart/form-data><input type=file name=file><button>Up</button></form>
