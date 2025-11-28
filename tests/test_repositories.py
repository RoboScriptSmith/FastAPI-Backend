import unittest
from app.database import Database
from app.repositories import BackendRepository

class TestBackendRepository(unittest.TestCase):
    def test_in_memory_db_lifecycle(self):
        repo = BackendRepository(Database(':memory:'))
        user = repo.create_user('repo@example.com', 'Repo Tester', 'hash')
        proj = repo.create_project(user['id'], 'Alpha', 'Desc')
        task = repo.create_task(user['id'], proj['id'], 'Task 1', 'high', 'todo')
        self.assertIsNotNone(task)
        self.assertEqual(repo.list_tasks(user['id'])['total'], 1)
