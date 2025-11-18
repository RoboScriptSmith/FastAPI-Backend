import unittest
from app.serializers import strip_internal_user_fields

class TestSer(unittest.TestCase):
    def test_strip(self):
        clean = strip_internal_user_fields({'id': 1, 'email': 'a@b.com', 'password_hash': 'secret'})
        self.assertNotIn('password_hash', clean)
