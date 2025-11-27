import unittest
from app.webhooks import sign_webhook
from app.webhook_verifier import verify_webhook_signature

class TestWV(unittest.TestCase):
    def test_verify(self):
        sig = sign_webhook(b'data', 'k')
        self.assertTrue(verify_webhook_signature(b'data', 'k', sig))
        self.assertFalse(verify_webhook_signature(b'data', 'k', 'bad'))
