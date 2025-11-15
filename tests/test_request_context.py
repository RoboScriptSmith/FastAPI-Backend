import unittest
from app.request_context import get_request_id, set_request_id

class TestCtx(unittest.TestCase):
    def test_ctx(self):
        set_request_id('req-123')
        self.assertEqual(get_request_id(), 'req-123')
