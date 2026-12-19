import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from model import calculate

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        body = json.dumps(data, allow_nan=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlparse(self.path).path == '/health':
            self.reply(200, {'status': 'ok'})
        else:
            self.reply(404, {'error': 'not found'})

    def do_POST(self):
        if urlparse(self.path).path != '/calculate':
            return self.reply(404, {'error': 'not found'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 65536:
                raise ValueError('invalid body size')
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError('expected a JSON object')
            self.reply(200, calculate(data))
        except (ValueError, KeyError, TypeError, OverflowError) as exc:
            self.reply(400, {'error': str(exc)})

if __name__ == '__main__':
    print('Listening on http://127.0.0.1:8000')
    ThreadingHTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
