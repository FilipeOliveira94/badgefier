"""A local server for web/dist that applies _redirects as Cloudflare Pages does: the first matching rule wins, even
over a file; status 200 serves the target at the requested address, 3xx redirects. `:name` matches within one path
segment. Unknown paths get 404.html with status 404."""
import http.server, os, re, socketserver, threading
from functools import partial


def rules(text):
    """[(source regex, target, status)] of a _redirects file."""
    out = []
    for line in text.splitlines():
        p = [] if line.lstrip().startswith('#') else line.split()
        if len(p) >= 2:
            rx = re.sub(r':([A-Za-z]\w*)', r'(?P<\1>[^/]+)', p[0].replace('.', r'\.').replace('*', '(?P<splat>.*)'))
            out.append((re.compile(f'^{rx}$'), p[1], int(p[2]) if len(p) > 2 else 302))
    return out


def resolve(rs, path):
    """(target, status) of the first rule that matches, or None."""
    for rx, to, status in rs:
        m = rx.match(path)
        if m:
            return re.sub(r':([A-Za-z]\w*)', lambda x: m.group(x.group(1)), to), status
    return None


class Handler(http.server.SimpleHTTPRequestHandler):
    rules = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        path, _, query = self.path.partition('?')
        hit = resolve(self.rules, path)
        if hit and hit[1] != 200:
            self.send_response(hit[1])
            self.send_header('Location', hit[0])
            self.end_headers()
            return
        if hit:
            self.path = hit[0]
        super().do_GET()

    def send_error(self, code, message=None, explain=None):
        page = os.path.join(self.directory, '404.html')
        if code != 404 or not os.path.isfile(page):
            return super().send_error(code, message, explain)
        body = open(page, 'rb').read()
        self.send_response(404)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Server(socketserver.ThreadingTCPServer):
    daemon_threads = True


def serve(directory):
    """Starts serving `directory` on a free local port; returns (server, base URL)."""
    f = os.path.join(directory, '_redirects')
    h = type('H', (Handler,), {'rules': rules(open(f, encoding='utf-8').read()) if os.path.isfile(f) else []})
    srv = Server(('127.0.0.1', 0), partial(h, directory=directory))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}'
