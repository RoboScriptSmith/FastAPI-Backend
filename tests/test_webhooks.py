import unittest
from app.webhooks import sign_webhook

class TestWH(unittest.TestCase):
    def test_sig(self):
        sig = sign_webhook(b'{"event":"ok"}', 'sec')
        self.assertEqual(len(sig), 64)
