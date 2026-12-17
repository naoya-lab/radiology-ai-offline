import unittest
from radiology_ai import answer

class OfflinePolicyTests(unittest.TestCase):
    def test_cloud_names_rejected_before_request(self):
        for model in ("gemma4:cloud", "MODEL-CLOUD", ""):
            with self.subTest(model=model):
                with self.assertRaises(ValueError):
                    answer("synthetic question", model, opener=object(), records=[])
