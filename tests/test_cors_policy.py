import unittest
from app.cors_policy import is_origin_allowed

class TestCORS(unittest.TestCase):
    def test_cors(self):
        self.assertTrue(is_origin_allowed('http://localhost:3000', ['http://localhost:3000']))
        self.assertFalse(is_origin_allowed('https://evil.test', ['http://localhost:3000']))
