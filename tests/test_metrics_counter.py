import unittest
from app.metrics_counter import RequestMetrics

class TestRM(unittest.TestCase):
    def test_inc(self):
        m = RequestMetrics()
        m.inc('/health', 200)
        self.assertEqual(m.snapshot()['/health:200'], 1)
