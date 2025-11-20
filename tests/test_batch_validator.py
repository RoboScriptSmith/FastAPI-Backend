import unittest
from app.batch_validator import partition_valid_ids

class TestBV(unittest.TestCase):
    def test_ids(self):
        self.assertEqual(partition_valid_ids([1, -2, 'x', 5]), ([1, 5], [-2, 'x']))
