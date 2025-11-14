import unittest
from app.token_revocation import RevocationList

class TestRev(unittest.TestCase):
    def test_revoke(self):
        rl = RevocationList()
        rl.revoke('tok1')
        self.assertTrue(rl.is_revoked('tok1'))
        self.assertFalse(rl.is_revoked('tok2'))
