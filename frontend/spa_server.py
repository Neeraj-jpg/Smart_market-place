import http.server, os, socketserver, sys
from pathlib import Path
PORT = int(os.environ.get('PORT','4173'))
ROOT = Path(__file__).parent / 'dist'
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def do_GET(self):
        path = self.translate_path(self.path)
        if not os.path.exists(path) or os.path.isdir(path) and not os.path.exists(os.path.join(path,'index.html')):
            self.path = '/index.html'
        return super().do_GET()
    def log_message(self, fmt, *args):
        sys.stdout.write("%s - %s\n" % (self.address_string(), fmt%args))
        sys.stdout.flush()
class TCP(socketserver.TCPServer):
    allow_reuse_address = True
with TCP(('0.0.0.0', PORT), Handler) as httpd:
    print(f'Serving {ROOT} on 0.0.0.0:{PORT}', flush=True)
    httpd.serve_forever()
