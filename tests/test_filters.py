import unittest
from app.filters import build_task_filter

class TestFilt(unittest.TestCase):
    def test_filter(self):
        self.assertEqual(build_task_filter('done', 'invalid'), {'status': 'done'})
