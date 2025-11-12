import unittest
from app.priority_ranker import sort_tasks_by_priority

class TestRank(unittest.TestCase):
    def test_sort(self):
        res = sort_tasks_by_priority([{'id': 1, 'priority': 'low'}, {'id': 2, 'priority': 'high'}])
        self.assertEqual([r['id'] for r in res], [2, 1])
