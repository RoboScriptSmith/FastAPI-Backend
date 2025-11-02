import unittest
from app.csv_export import tasks_to_csv

class TestCSV(unittest.TestCase):
    def test_csv(self):
        out = tasks_to_csv([{'id': 1, 'title': 'Ship API', 'status': 'done', 'priority': 'high'}])
        self.assertIn('Ship API', out)
