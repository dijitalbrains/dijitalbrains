"""Local preview server that behaves like the production .htaccess for URLs.

  python3 tools/serve.py            serve dist/ on http://localhost:8000
  python3 tools/serve.py DIR PORT   serve another folder

- /about   -> about.html   (clean URLs, no trailing slash)
- unknown  -> 404.html with status 404
Standard library only. To try the contact form locally, use PHP's server instead:
  php -S localhost:8000 -t dist tools/php-router.php
"""
import http.server, io, socketserver, sys
from pathlib import Path


def make_handler(root):
    root = Path(root).resolve()

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(root), **kw)

        def log_message(self, *a):
            pass

        def send_head(self):
            path = self.path.split('?', 1)[0].split('#', 1)[0]
            if path == '/':
                path = '/index.html'
            rel = path.lstrip('/')
            if not (root / rel).is_file() and (root / (rel + '.html')).is_file():
                self.path = path + '.html'
            elif not (root / rel).is_file():
                body = (root / '404.html').read_bytes()
                self.send_response(404)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                return io.BytesIO(body)
            return super().send_head()

    return Handler


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == '__main__':
    ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / 'dist').resolve()
    PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8000
    print(f'Serving {ROOT} on http://localhost:{PORT}')
    Server(('127.0.0.1', PORT), make_handler(ROOT)).serve_forever()
