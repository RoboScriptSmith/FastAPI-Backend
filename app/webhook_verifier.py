import hmac
from app.webhooks import sign_webhook

def verify_webhook_signature(payload: bytes, secret: str, header_sig: str) -> bool:
    expected = sign_webhook(payload, secret)
    return hmac.compare_digest(expected, (header_sig or '').strip())
