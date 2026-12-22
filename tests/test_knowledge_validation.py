import unittest
from app.validation import validate

class KnowledgeValidationTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(id="test", title="test", summary="test", source="https://example.org", limitations="test", checked="2026-12-22", keywords=["test"])

    def test_valid(self):
        self.assertEqual(validate([self.record]), [self.record])

    def test_invalid_fields(self):
        for changes in ({"keywords":[]}, {"checked":"2026-02-30"}, {"source":"https://"}, {"source":"https://user@example.org"}, {"year":True}, {"id":" test"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate([dict(self.record, **changes)])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate([self.record, self.record.copy()])

    def test_non_object(self):
        with self.assertRaises(ValueError):
            validate([None])
