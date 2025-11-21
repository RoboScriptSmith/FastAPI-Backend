import unittest
from app.retry_jitter import backoff_with_jitter

class TestRJ(unittest.TestCase):
    def test_jitter(self):
        val = backoff_with_jitter(2, base=0.5, seed=1)
        self.assertGreaterEqual(val, 2.0)
        self.assertLessEqual(val, 2.5)
