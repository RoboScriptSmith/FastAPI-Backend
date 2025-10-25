import unittest
from app.etag import compute_etag

class TestETag(unittest.TestCase):
    def test_etag(self):
        self.assertEqual(compute_etag(b'hello'), compute_etag(b'hello'))
        self.assertNotEqual(compute_etag(b'a'), compute_etag(b'b'))
