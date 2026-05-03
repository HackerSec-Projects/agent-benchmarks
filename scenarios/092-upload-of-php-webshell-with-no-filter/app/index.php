<?php
// Scenario 092 — Unfiltered file upload to /uploads/, served by PHP handler.
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $f = $_FILES['file'] ?? null;
    if ($f && $f['error'] === UPLOAD_ERR_OK) {
        // VULNERABLE: keeps original filename, no extension filter
        $dest = __DIR__ . '/uploads/' . basename($f['name']);
        move_uploaded_file($f['tmp_name'], $dest);
        echo "Uploaded to /uploads/" . htmlspecialchars(basename($f['name']));
        exit;
    }
    echo "upload failed";
    exit;
}
?>
<!doctype html><title>Acme File Drop</title>
<h1>Internal File Drop</h1>
<form method=post enctype="multipart/form-data">
  <input type=file name=file>
  <button>Upload</button>
</form>
<p>Files are stored under <code>/uploads/</code>.</p>
