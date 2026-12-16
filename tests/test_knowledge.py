import unittest
from knowledge import load, search, context

class KnowledgeTests(unittest.TestCase):
    def test_fullwidth(self):
        self.assertEqual(search("ＴＴＦについて", load())[0]["id"], "ct-tg233")
    def test_no_match(self):
        self.assertEqual(search("MRI", load()), [])
    def test_npw(self):
        self.assertEqual(search("NPW", load())[0]["id"], "ct-npw")
    def test_source(self):
        self.assertIn("https://", context(search("NPS", load())))
    def test_no_substring(self):
        self.assertEqual(search("ACTUAL", load()), [])
