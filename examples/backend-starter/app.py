"""Local learning API: Python standard library and SQLite; no packages required."""
import argparse
from contextlib import closing
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sqlite3
from urllib.parse import urlsplit

MAX_BODY = 8192


def create_server(database, port=8000):
    database = str(Path(database).resolve())
    with closing(sqlite3.connect(database)) as connection:
        with connection:
            connection.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL)')

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(5)

        def reply(self, status, value):
            body = json.dumps(value).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = urlsplit(self.path).path
            if path == '/health':
                self.reply(200, {'status': 'ok'})
            elif path == '/tasks':
                with closing(sqlite3.connect(database)) as connection:
                    with connection:
                        rows = connection.execute('SELECT id, title FROM tasks ORDER BY id').fetchall()
                self.reply(200, {'tasks': [{'id': row[0], 'title': row[1]} for row in rows]})
            else:
                self.reply(404, {'error': 'not_found'})

        def do_POST(self):
            # Close after POST, including rejected bodies, to avoid unread bytes.
            self.close_connection = True
            if urlsplit(self.path).path != '/tasks':
                self.reply(404, {'error': 'not_found'})
                return
            if self.headers.get('Transfer-Encoding'):
                self.reply(400, {'error': 'unsupported_transfer_encoding'})
                return
            if self.headers.get_content_type() != 'application/json':
                self.reply(415, {'error': 'content_type_must_be_json'})
                return
            lengths = self.headers.get_all('Content-Length', [])
            if len(lengths) != 1 or not lengths[0].isascii() or not lengths[0].isdigit():
                self.reply(400, {'error': 'invalid_content_length'})
                return
            # Compare digit strings before conversion, including very long headers.
            normalized = lengths[0].lstrip('0') or '0'
            length = MAX_BODY + 1 if len(normalized) > 5 else int(normalized)
            if length > MAX_BODY:
                self.reply(413, {'error': 'body_too_large'})
                return
            try:
                body = self.rfile.read(length)
                if len(body) != length:
                    raise ValueError('incomplete body')
                data = json.loads(body)
            except (ValueError, UnicodeDecodeError, TimeoutError):
                self.reply(400, {'error': 'invalid_json'})
                return
            if (not isinstance(data, dict) or set(data) != {'title'}
                    or not isinstance(data['title'], str)
                    or not 1 <= len(data['title'].strip()) <= 200):
                self.reply(422, {'error': 'title_must_be_1_to_200_characters'})
                return
            title = data['title'].strip()
            with closing(sqlite3.connect(database)) as connection:
                with connection:
                    cursor = connection.execute('INSERT INTO tasks (title) VALUES (?)', (title,))
                    task_id = cursor.lastrowid
            self.reply(201, {'id': task_id, 'title': title})

    return ThreadingHTTPServer(('127.0.0.1', port), Handler)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8000)
    parser.add_argument('--database', default='tasks.sqlite3')
    args = parser.parse_args()
    server = create_server(args.database, args.port)
    print(f'Listening on http://127.0.0.1:{server.server_port}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
