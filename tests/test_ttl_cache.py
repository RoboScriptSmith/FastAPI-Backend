import unittest
from app.ttl_cache import TTLCache

class TestTTL(unittest.TestCase):
    def test_ttl(self):
        c = TTLCache(10.0)
        c.set('k', 42, now=1.0)
        self.assertEqual(c.get('k', now=5.0), 42)
        self.assertIsNone(c.get('k', now=12.0))
