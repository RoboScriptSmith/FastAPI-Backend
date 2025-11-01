import unittest
from app.task_stats import summarize_task_counts

class TestTS(unittest.TestCase):
    def test_counts(self):
        res = summarize_task_counts([{'status': 'todo'}, {'status': 'done'}, {'status': 'done'}])
        self.assertEqual(res, {'todo': 1, 'in_progress': 0, 'done': 2})
