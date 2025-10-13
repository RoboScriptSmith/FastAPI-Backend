import unittest
from app.pagination import clamp_pagination

class TestPag(unittest.TestCase):
    def test_clamp(self):
        self.assertEqual(clamp_pagination(500, -3), (100, 0))
