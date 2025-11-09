import unittest
from app.password_policy import check_password_strength

class TestPW(unittest.TestCase):
    def test_policy(self):
        self.assertEqual(check_password_strength('StrongPass9'), [])
        self.assertIn('needs_digit', check_password_strength('WeakPass'))
