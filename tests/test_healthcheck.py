import unittest
from app.healthcheck import build_readiness

class TestHC(unittest.TestCase):
    def test_hc(self):
        self.assertEqual(build_readiness(True), {'ready': True, 'database': 'up'})
