"""A local server for web/dist that applies _redirects and _headers as Cloudflare Pages does: the first matching rule
wins, even over a file; status 200 serves the target at the requested address, 3xx redirects. `:name` matches within
one path segment. Pages have one address: /x and /x/index.html go to /x/ (308). Unknown paths get 404.html with
status 404."""
import http.server, os, re, socketserver, sys, threading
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


def headers(text):
    """[(path regex, {name: value})] of a _headers file; blocks for a full https:// address are for other hosts."""
    out = []
    for line in text.splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        if not line[0].isspace():
            out.append((re.compile('^' + re.escape(line.strip()).replace(r'\*', '.*') + '$'), {}))
        else:
            k, v = line.split(':', 1)
            out[-1][1][k.strip()] = v.strip()
    return out


class Handler(http.server.SimpleHTTPRequestHandler):
    rules = []
    headers_for = []

    def end_headers(self):
        path = self.asked.partition('?')[0]
        out = {} if self.redirecting else {'Cache-Control': 'public, max-age=0, must-revalidate'}  # Pages' default
        for rx, hs in self.headers_for:
            if rx.match(path):
                out.update(hs)
        for k, v in out.items():
            self.send_header(k, v)
        super().end_headers()

    def redirect(self, status, to):
        self.redirecting = True
        self.send_response(status)
        self.send_header('Location', to)
        self.send_header('Content-Length', '0')
        self.end_headers()

    def log_message(self, *a):
        pass

    def do_GET(self):
        self.asked, self.redirecting = self.path, False
        path, _, query = self.path.partition('?')
        hit = resolve(self.rules, path)
        if hit and hit[1] != 200:
            return self.redirect(*hit[::-1])
        if hit:
            self.path = hit[0]
        elif os.path.isdir(os.path.join(self.directory, '_astro')):  # not the old app: tests move between its #routes at /index.html
            q = '?' + query if query else ''
            if path.endswith('/index.html'):
                return self.redirect(308, path[:-len('index.html')] + q)
            if not path.endswith('/') and os.path.isfile(os.path.join(self.directory, path.lstrip('/'), 'index.html')):
                return self.redirect(308, path + '/' + q)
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

    def handle_error(self, request, client_address):
        if not isinstance(sys.exception(), ConnectionError):  # a page left while it was loading
            super().handle_error(request, client_address)


def serve(directory):
    """Starts serving `directory` on a free local port; returns (server, base URL)."""
    read = lambda name: open(os.path.join(directory, name), encoding='utf-8').read() if os.path.isfile(os.path.join(directory, name)) else ''
    h = type('H', (Handler,), {'rules': rules(read('_redirects')), 'headers_for': headers(read('_headers'))})
    srv = Server(('127.0.0.1', 0), partial(h, directory=directory))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}'
