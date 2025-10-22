import unittest
from app.headers import extract_bearer_token

class TestHdr(unittest.TestCase):
    def test_bearer(self):
        self.assertEqual(extract_bearer_token('Bearer abc.def'), 'abc.def')
        self.assertEqual(extract_bearer_token('Basic 123'), '')
