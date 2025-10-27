import unittest
from app.retry_policy import backoff_delay

class TestRP(unittest.TestCase):
    def test_delay(self):
        self.assertEqual(backoff_delay(0, 0.5), 0.5)
        self.assertEqual(backoff_delay(3, 0.5), 4.0)
