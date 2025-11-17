import unittest
from app.audit_formatter import format_audit_event

class TestAF(unittest.TestCase):
    def test_fmt(self):
        line = format_audit_event({'user_id': 2, 'action': 'task.created', 'resource': 'task:9'})
        self.assertIn('task.created -> task:9', line)
