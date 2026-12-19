import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from radiology_ai import answer, save, NoRedirect

class Fake:
    def open(self, request, timeout):
        if request.full_url.endswith("/api/tags"):
            assert request.data is None
            return io.BytesIO(b'{"models":[{"name":"local:14b"}]}')
        assert request.full_url == "http://127.0.0.1:11434/api/chat"
        assert json.loads(request.data)["stream"] is False
        return io.BytesIO(b'{"message":{"content":"test"}}')

class CoreTests(unittest.TestCase):
    def test_local_request(self):
        self.assertEqual(answer("MRI", "local:14b", Fake(), []), "test\n\n登録資料の一致なし。根拠未確認。")
    def test_cloud_rejected(self):
        with self.assertRaises(ValueError):
            answer("MRI", "model-cloud", Fake())
    def test_redirect_rejected(self):
        with self.assertRaises(RuntimeError):
            NoRedirect().redirect_request()
    def test_history(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "history.sqlite3"
            save("質問", "回答", path)
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute("SELECT question, answer FROM history").fetchone(), ("質問", "回答"))
