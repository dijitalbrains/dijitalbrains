<?php
/**
 * Contact form endpoint: POST /contact.php  ->  emails the enquiry to TO with PHP mail().
 * Called by src/js/contact.js (fetch, JSON reply). Works on PHP 7.4 and 8.x, no extensions beyond the defaults.
 *
 * Protection:
 *  - same-origin check (Origin header must match this host)
 *  - honeypot field "website" (hidden from people; bots fill it)        -> silently accepted, not sent
 *  - time trap "t" (page-load time set by JS; < MIN_SECONDS = a bot)    -> silently accepted, not sent
 *  - rate limit per IP (MAX_PER_HOUR)                                   -> 429
 *  - server-side validation mirroring the form's rules, length limits
 *  - header injection: user input never goes into a mail header except a validated Reply-To address;
 *    the subject is encoded
 * Local testing without sending mail:  CONTACT_DRY_RUN=1 php -S localhost:8000 -t dist tools/php-router.php
 * (the message is written to the system temp folder instead).
 */
declare(strict_types=1);

const TO = 'info@dijitalbrains.org';
const FROM = 'no-reply@dijitalbrains.org';   // a dijitalbrains.org address, so SPF/DKIM pass
const FROM_NAME = 'Dijital Brains Website';
const MIN_SECONDS = 3;
const MAX_PER_HOUR = 5;
const MAX_BYTES = 20000;

ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex');

function reply(int $code, array $body): void
{
    http_response_code($code);
    echo json_encode($body);
    exit;
}

function wants_json(): bool
{
    return strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
}

function done(): void
{
    // fetch() gets JSON; a plain form post (no JS) is sent back to the contact page
    if (!wants_json()) {
        header('Location: /contact', true, 303);
        exit;
    }
    reply(200, ['ok' => true]);
}

function field(string $name, int $max, bool $multiline = false): string
{
    $v = $_POST[$name] ?? '';
    if (!is_string($v)) {
        return '';
    }
    $v = trim(str_replace("\r\n", "\n", $v));
    // drop control characters (keep newlines and tabs in the message only)
    $v = preg_replace($multiline ? '/[\x00-\x08\x0B-\x1F\x7F]/u' : '/[\x00-\x1F\x7F]/u', '', $v) ?? '';
    return function_exists('mb_substr') ? mb_substr($v, 0, $max) : substr($v, 0, $max);
}

function client_ip(): string
{
    return $_SERVER['REMOTE_ADDR'] ?? 'unknown';
}

function rate_limited(): bool
{
    $home = dirname(__DIR__) . '/tmp';   // cPanel: ~/tmp, outside the web root
    $dir = (is_dir($home) && is_writable($home) ? $home : sys_get_temp_dir()) . '/db-contact';
    if (!is_dir($dir) && !@mkdir($dir, 0700, true)) {
        return false;   // fail open: never lose a real enquiry because of the limiter
    }
    $file = $dir . '/' . hash('sha256', client_ip()) . '.json';
    $now = time();
    $hits = is_file($file) ? (json_decode((string)@file_get_contents($file), true) ?: []) : [];
    $hits = array_values(array_filter($hits, function ($t) use ($now) { return is_int($t) && $t > $now - 3600; }));
    if (count($hits) >= MAX_PER_HOUR) {
        return true;
    }
    $hits[] = $now;
    @file_put_contents($file, json_encode($hits), LOCK_EX);
    return false;
}

// ---- request checks
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    reply(405, ['ok' => false, 'error' => 'method']);
}
if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > MAX_BYTES) {
    reply(413, ['ok' => false, 'error' => 'size']);
}
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '') {
    $o = parse_url($origin);
    $originHost = ($o['host'] ?? '') . (isset($o['port']) ? ':' . $o['port'] : '');
    if (strcasecmp($originHost, $_SERVER['HTTP_HOST'] ?? '') !== 0) {
        reply(403, ['ok' => false, 'error' => 'origin']);
    }
}

// ---- spam traps: pretend success so bots learn nothing
$t = (int)($_POST['t'] ?? 0);
if (field('website', 200) !== '' || $t <= 0 || (time() * 1000 - $t) < MIN_SECONDS * 1000) {
    done();
}

// ---- validation (same rules as the form)
$name = field('name', 100);
$email = field('email', 254);
$org = field('org', 150);
$help = field('help', 100);
$msg = field('msg', 5000, true);
$errors = [];
if ((function_exists('mb_strlen') ? mb_strlen($name) : strlen($name)) < 2) {
    $errors[] = 'name';
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $errors[] = 'email';
}
if ((function_exists('mb_strlen') ? mb_strlen($msg) : strlen($msg)) < 5) {
    $errors[] = 'msg';
}
if ($errors) {
    reply(422, ['ok' => false, 'error' => 'invalid', 'fields' => $errors]);
}
if (rate_limited()) {
    reply(429, ['ok' => false, 'error' => 'rate']);
}

// ---- the email
$subject = 'Website enquiry from ' . $name;
$body = "New enquiry from the website contact form.\n\n"
    . "Name:     $name\n"
    . "Email:    $email\n"
    . 'Company:  ' . ($org !== '' ? $org : '-') . "\n"
    . 'Interest: ' . ($help !== '' ? $help : '-') . "\n\n"
    . "Message:\n$msg\n\n"
    . "--\nSent from https://dijitalbrains.org/contact on " . gmdate('Y-m-d H:i') . " UTC\n"
    . 'IP: ' . client_ip() . "\n"
    . 'Browser: ' . substr(preg_replace('/[\x00-\x1F\x7F]/', '', $_SERVER['HTTP_USER_AGENT'] ?? '-') ?? '-', 0, 200) . "\n"
    . "Reply to this email to answer $name directly.\n";
$headers = implode("\r\n", [
    'From: ' . FROM_NAME . ' <' . FROM . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
    'X-Mailer: dijitalbrains.org contact form',
]);
$encodedSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';
$encodedBody = chunk_split(base64_encode($body));

if (getenv('CONTACT_DRY_RUN')) {
    $sent = (bool)file_put_contents(sys_get_temp_dir() . '/db-contact-last.eml',
        "To: " . TO . "\r\nSubject: $encodedSubject\r\n$headers\r\n\r\n$encodedBody");
} else {
    $sent = mail(TO, $encodedSubject, $encodedBody, $headers, '-f' . FROM);
}
if (!$sent) {
    error_log('contact.php: mail() failed');
    reply(500, ['ok' => false, 'error' => 'send']);
}
done();
