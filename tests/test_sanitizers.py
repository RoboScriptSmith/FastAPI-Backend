import unittest
from app.sanitizers import trim_payload_strings

class TestSan(unittest.TestCase):
    def test_trim(self):
        self.assertEqual(trim_payload_strings({'title': '  hi  ', 'id': 1}), {'title': 'hi', 'id': 1})
