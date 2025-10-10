import asyncio
from pathlib import Path
import tempfile
import unittest
import httpx

from app.config import Settings
from app.main import create_app


class TestFastAPIBackend(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = create_app(
            Settings(
                jwt_secret="unit-test-secret",
                database_path=str(Path(self.tmp.name) / "api.db"),
                rate_limit_requests=100,
            )
        )

    def tearDown(self):
        self.tmp.cleanup()

    def _req(self, method: str, path: str, **kwargs):
        async def _call():
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=self.app), base_url="http://testserver") as c:
                return await c.request(method, path, **kwargs)
        return asyncio.run(_call())

    def test_auth_tenant_isolation_and_crud(self):
        h = self._req("GET", "/health")
        self.assertEqual(h.status_code, 200)
        self.assertIn("X-Request-ID", h.headers)

        reg = self._req("POST", "/api/v1/auth/register", json={"email": "u1@example.com", "full_name": "Aditya", "password": "secret99"})
        self.assertEqual(reg.status_code, 201)
        tok = self._req("POST", "/api/v1/auth/login", json={"email": "u1@example.com", "password": "secret99"}).json()["access_token"]
        hdr = {"Authorization": f"Bearer {tok}"}

        me = self._req("GET", "/api/v1/auth/me", headers=hdr)
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["email"], "u1@example.com")

        proj = self._req("POST", "/api/v1/projects", json={"name": "Core API", "description": "Milestone 1"}, headers=hdr).json()
        task = self._req("POST", "/api/v1/tasks", json={"project_id": proj["id"], "title": "Write tests", "priority": "high"}, headers=hdr)
        self.assertEqual(task.status_code, 201)
        tid = task.json()["id"]

        listed = self._req("GET", "/api/v1/tasks?priority=high", headers=hdr).json()
        self.assertEqual(listed["total"], 1)

        patched = self._req("PATCH", f"/api/v1/tasks/{tid}", json={"status": "done"}, headers=hdr)
        self.assertEqual(patched.status_code, 200)
        self.assertEqual(patched.json()["status"], "done")

        # Second user cannot access user 1's task
        self._req("POST", "/api/v1/auth/register", json={"email": "u2@example.com", "full_name": "Other", "password": "secret99"})
        tok2 = self._req("POST", "/api/v1/auth/login", json={"email": "u2@example.com", "password": "secret99"}).json()["access_token"]
        other_del = self._req("DELETE", f"/api/v1/tasks/{tid}", headers={"Authorization": f"Bearer {tok2}"})
        self.assertEqual(other_del.status_code, 404)

        audit = self._req("GET", "/api/v1/audit", headers=hdr)
        self.assertEqual(audit.status_code, 200)
        self.assertGreaterEqual(len(audit.json()["events"]), 3)


if __name__ == "__main__":
    unittest.main()
