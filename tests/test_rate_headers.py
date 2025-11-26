import unittest
from app.rate_headers import format_rate_headers

class TestRLH(unittest.TestCase):
    def test_headers(self):
        h = format_rate_headers(100, -1, 60)
        self.assertEqual(h['X-RateLimit-Remaining'], '0')
