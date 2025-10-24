import unittest
from app.rbac import has_permission

class TestRBAC(unittest.TestCase):
    def test_rbac(self):
        self.assertTrue(has_permission('admin', 'delete'))
        self.assertFalse(has_permission('viewer', 'write'))
