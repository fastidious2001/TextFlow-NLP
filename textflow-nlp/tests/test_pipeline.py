import unittest

from src.textflow.pipeline import analyze_text, normalize_text, tokenize


class PipelineTests(unittest.TestCase):
    def test_normalize_text(self):
        self.assertEqual(normalize_text("  Hello   WORLD "), "hello world")

    def test_tokenize(self):
        self.assertEqual(tokenize("TextFlow's simple test!"), ["textflow's", "simple", "test"])

    def test_analysis_counts(self):
        result = analyze_text("cat dog cat")
        self.assertEqual(result["token_count"], 3)
        self.assertEqual(result["unique_token_count"], 2)
        self.assertEqual(result["top_terms"][0], {"term": "cat", "count": 2})

    def test_invalid_top_k(self):
        with self.assertRaises(ValueError):
            analyze_text("hello", top_k=0)


if __name__ == "__main__":
    unittest.main()
