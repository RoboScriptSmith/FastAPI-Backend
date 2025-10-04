import unittest
from app.security import create_access_token, decode_access_token, hash_password, verify_password


class TestSecurity(unittest.TestCase):
    def test_password_hashing_and_jwt_roundtrip(self):
        pw_hash = hash_password("MyStrongPass!2025", iterations=10_000)
        self.assertTrue(verify_password("MyStrongPass!2025", pw_hash))
        self.assertFalse(verify_password("WrongPass", pw_hash))

        token = create_access_token("aditya@example.com", 7, "secret-key", ttl_seconds=120)
        claims = decode_access_token(token, "secret-key")
        self.assertEqual(claims["sub"], "aditya@example.com")
        self.assertEqual(claims["uid"], 7)

        with self.assertRaises(ValueError):
            decode_access_token(token, "wrong-secret")


if __name__ == "__main__":
    unittest.main()
