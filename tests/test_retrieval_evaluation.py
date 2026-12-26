import unittest
from evaluation.retrieval import evaluate

class RetrievalEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.records = [{"id":"a","keywords":["MRI","磁場"]},
                        {"id":"b","keywords":["MRI"]}]
    def test_rank_and_recall(self):
        result = evaluate(self.records, [{"question":"MRI 磁場","expected_ids":["b","a"]}], 1)
        self.assertEqual(result["recall_at_k"], 0.5)
        self.assertEqual(result["mrr_at_k"], 1)
    def test_second_rank(self):
        result = evaluate(self.records, [{"question":"MRI 磁場","expected_ids":["b"]}], 2)
        self.assertEqual(result["mrr_at_k"], 0.5)
    def test_miss_and_negative(self):
        result = evaluate(self.records, [{"question":"CT","expected_ids":["a"]},
                                        {"question":"天気","expected_ids":[]}])
        self.assertEqual(result["recall_at_k"], 0)
        self.assertEqual(result["mrr_at_k"], 0)
        self.assertEqual(result["abstention_rate"], 1)
    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            evaluate(self.records, [{"question":"MRI","expected_ids":["unknown"]}])
    def test_false_positive(self):
        result = evaluate(self.records, [{"question":"MRI","expected_ids":[]}])
        self.assertEqual(result["abstention_rate"], 0)
        self.assertIsNone(result["mrr_at_k"])
