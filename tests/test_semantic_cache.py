import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from semantic_cache import SemanticCache

class TestSemanticCache(unittest.TestCase):
    def test_cache_hit(self):
        cache = SemanticCache(threshold=0.99)
        cache.put("q1", [1, 0, 0], "response1")
        
        # Exact match
        res, score = cache.get("q1", [1, 0, 0])
        self.assertIsNotNone(res)
        self.assertEqual(res, "response1")
        self.assertAlmostEqual(score, 1.0)
        
    def test_cache_miss(self):
        cache = SemanticCache(threshold=0.99)
        cache.put("q1", [1, 0, 0], "response1")
        
        # Completely different vector
        res, score = cache.get("q2", [0, 1, 0])
        self.assertIsNone(res)

if __name__ == '__main__':
    unittest.main()
