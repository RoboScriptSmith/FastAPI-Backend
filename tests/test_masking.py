import unittest
from app.masking import mask_email

class TestMask(unittest.TestCase):
    def test_mask(self):
        self.assertEqual(mask_email('aditya@example.com'), 'ad***@example.com')
