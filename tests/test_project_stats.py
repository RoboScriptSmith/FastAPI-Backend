import unittest
from app.project_stats import completion_rate

class TestPS(unittest.TestCase):
    def test_rate(self):
        self.assertEqual(completion_rate([]), 0.0)
        self.assertEqual(completion_rate([{'status': 'done'}, {'status': 'todo'}]), 50.0)
