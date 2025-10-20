import unittest
from app.sorting import sanitize_sort_field

class TestSort(unittest.TestCase):
    def test_sort(self):
        self.assertEqual(sanitize_sort_field('priority'), 'priority')
        self.assertEqual(sanitize_sort_field('DROP TABLE'), 'id')
