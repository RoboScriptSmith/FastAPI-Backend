import unittest
from app.feature_flags import FeatureFlags

class TestFF(unittest.TestCase):
    def test_flags(self):
        ff = FeatureFlags({'audit': True})
        self.assertTrue(ff.is_enabled('audit'))
        self.assertFalse(ff.is_enabled('beta'))
