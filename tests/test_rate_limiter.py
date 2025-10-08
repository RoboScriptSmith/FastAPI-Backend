import unittest
from app.middleware import SlidingWindowRateLimiter


class TestRateLimiter(unittest.TestCase):
    def test_sliding_window_enforcement_and_recovery(self):
        limiter = SlidingWindowRateLimiter(max_requests=2, window_seconds=10)
        self.assertTrue(limiter.allow("ip1", now=100.0))
        self.assertTrue(limiter.allow("ip1", now=102.0))
        self.assertFalse(limiter.allow("ip1", now=105.0))
        self.assertTrue(limiter.allow("ip1", now=111.0))


if __name__ == "__main__":
    unittest.main()
