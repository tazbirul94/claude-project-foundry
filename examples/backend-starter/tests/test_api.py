import http.client
import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest

spec = importlib.util.spec_from_file_location('starter_app', Path(__file__).resolve().parents[1] / 'app.py')
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)
create_server = app.create_server


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = Path(self.temp.name) / 'test.sqlite3'
        self.start_server()

    def start_server(self):
        self.server = create_server(self.database, port=0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def stop_server(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def tearDown(self):
        self.stop_server()
        self.temp.cleanup()

    def request(self, method, path, body=None, content_type='application/json'):
        connection = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=5)
        try:
            connection.request(method, path, body, {'Content-Type': content_type})
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    def test_create_list_and_persist_across_restart(self):
        self.assertEqual(self.request('GET', '/tasks'), (200, {'tasks': []}))
        # Quotes are stored as data, never interpolated into SQL.
        title = "Learn SQL'); DROP TABLE tasks; --"
        status, task = self.request('POST', '/tasks', json.dumps({'title': title}))
        self.assertEqual(status, 201)
        self.assertEqual(task, {'id': 1, 'title': title})
        self.stop_server()
        self.start_server()
        self.assertEqual(self.request('GET', '/tasks'), (200, {'tasks': [task]}))

    def test_health_and_unknown_routes(self):
        self.assertEqual(self.request('GET', '/health'), (200, {'status': 'ok'}))
        self.assertEqual(self.request('GET', '/missing')[0], 404)
        self.assertEqual(self.request('POST', '/missing', '{}')[0], 404)

    def test_reject_invalid_titles_and_shapes_without_writing(self):
        for data in ({}, [], None, {'title': 1}, {'title': ' '},
                     {'title': 'x' * 201}, {'title': 'ok', 'admin': True}):
            with self.subTest(data=data):
                self.assertEqual(self.request('POST', '/tasks', json.dumps(data))[0], 422)
        self.assertEqual(self.request('GET', '/tasks'), (200, {'tasks': []}))

    def test_reject_bad_json_media_type_and_oversized_body(self):
        self.assertEqual(self.request('POST', '/tasks', '{')[0], 400)
        self.assertEqual(self.request('POST', '/tasks', b'\xff')[0], 400)
        self.assertEqual(self.request('POST', '/tasks', '{}', 'text/plain')[0], 415)
        self.assertEqual(self.request('POST', '/tasks', 'x' * 8193)[0], 413)

    def test_trim_title(self):
        self.assertEqual(self.request('POST', '/tasks', '{"title":"  Learn HTTP  "}'),
                         (201, {'id': 1, 'title': 'Learn HTTP'}))


if __name__ == '__main__':
    unittest.main()
