import unittest
from app.validators import is_valid_email

class TestVal(unittest.TestCase):
    def test_email(self):
        self.assertTrue(is_valid_email('user@example.com'))
        self.assertFalse(is_valid_email('bad-email'))
