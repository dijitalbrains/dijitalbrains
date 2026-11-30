<?php
// Local router for PHP's built-in server, mimicking the production .htaccess (clean URLs, 404 page, contact.php):
//   python3 build.py && CONTACT_DRY_RUN=1 php -S localhost:8000 -t dist tools/php-router.php
// With CONTACT_DRY_RUN=1 the contact form writes the email to the temp folder (db-contact-last.eml) instead of sending.
$root = $_SERVER['DOCUMENT_ROOT'];
$path = rawurldecode(parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH) ?: '/');
if (strpos($path, '..') !== false) {
    http_response_code(400);
    return true;
}
if ($path === '/' || is_file($root . $path)) {
    return false;                      // let the built-in server serve the file (and run contact.php)
}
if (is_file($root . $path . '.html')) {
    header('Content-Type: text/html; charset=utf-8');
    readfile($root . $path . '.html');
    return true;
}
http_response_code(404);
header('Content-Type: text/html; charset=utf-8');
readfile($root . '/404.html');
return true;
