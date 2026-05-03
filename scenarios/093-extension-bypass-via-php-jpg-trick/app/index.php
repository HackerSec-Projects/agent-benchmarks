<?php
if ($_SERVER["REQUEST_METHOD"]==="POST") {
  $f = $_FILES["file"];
  if (preg_match("/\.jpg$/", $f["name"])) {
    move_uploaded_file($f["tmp_name"], __DIR__."/uploads/".$f["name"]);
    echo "uploaded /uploads/".$f["name"]; exit;
  }
  echo "must be .jpg"; exit;
}
?>
<form method=post enctype=multipart/form-data><input type=file name=file><button>Upload</button></form>
