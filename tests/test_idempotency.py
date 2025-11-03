import unittest
from app.idempotency import IdempotencyCache

class TestIdem(unittest.TestCase):
    def test_cache(self):
        c = IdempotencyCache()
        n = {'v': 0}
        def mk():
            n['v'] += 1
            return n['v']
        self.assertEqual(c.get_or_store('k1', mk), 1)
        self.assertEqual(c.get_or_store('k1', mk), 1)
