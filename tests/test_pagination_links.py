import unittest
from app.pagination_links import has_next_page

class TestPL(unittest.TestCase):
    def test_next(self):
        self.assertTrue(has_next_page(25, 10, 0))
        self.assertFalse(has_next_page(25, 10, 20))
