import unittest
from app.errors import DomainError

class TestErr(unittest.TestCase):
    def test_err(self):
        e = DomainError('conflict', 'Already exists', 409)
        self.assertEqual(e.status_code, 409)
