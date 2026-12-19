import unittest
from radiology_ai import answer

class OfflinePolicyTests(unittest.TestCase):
    def test_cloud_names_rejected_before_request(self):
        for model in ("gemma4:cloud", "MODEL-CLOUD", ""):
            with self.subTest(model=model):
                with self.assertRaises(ValueError):
                    answer("synthetic question", model, opener=object(), records=[])

    def test_preflight_failures_never_send_question(self):
        import io
        import json
        class Fake:
            def __init__(self, payload):
                self.payload = payload
                self.calls = []
            def open(self, request, timeout):
                self.calls.append((request.full_url, request.data))
                if isinstance(self.payload, Exception):
                    raise self.payload
                return io.BytesIO(self.payload)
        for payload in (b'{"models":[]}', b'{"models":null}', b'{"models":[{}]}',
                        b'not json', OSError("offline")):
            with self.subTest(payload=payload):
                fake = Fake(payload)
                with self.assertRaises((ValueError, RuntimeError)):
                    answer("synthetic question", "local:14b", fake, [])
                self.assertEqual(fake.calls, [("http://127.0.0.1:11434/api/tags", None)])
