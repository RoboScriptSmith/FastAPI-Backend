import unittest
from app.config import Settings
from app.env_check import is_production_secret_configured

class TestEnv(unittest.TestCase):
    def test_guard(self):
        self.assertFalse(is_production_secret_configured(Settings(app_env='production')))
        self.assertTrue(is_production_secret_configured(Settings(app_env='production', jwt_secret='prod-32byte-key')))
