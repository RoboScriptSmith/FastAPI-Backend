"""Data-access repositories with tenant ownership checks and pagination."""

from datetime import datetime, timezone
from typing import Dict, List, Optional
import sqlite3

from app.database import Database


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class BackendRepository:
    def __init__(self, db: Database):
        self.db = db

    def create_user(self, email: str, full_name: str, password_hash: str) -> Optional[Dict]:
        now = _now_iso()
        try:
            with self.db.connect() as conn:
                cur = conn.execute(
                    "INSERT INTO users (email, full_name, password_hash, created_at) VALUES (?, ?, ?, ?)",
                    (email.strip().lower(), full_name.strip(), password_hash, now),
                )
                uid = cur.lastrowid
                return {"id": uid, "email": email.strip().lower(), "full_name": full_name.strip(), "created_at": now}
        except sqlite3.IntegrityError:
            return None

    def get_user_by_email(self, email: str) -> Optional[Dict]:
        with self.db.connect() as conn:
            row = conn.execute("SELECT * FROM users WHERE email = ?", (email.strip().lower(),)).fetchone()
        return dict(row) if row else None

    def create_project(self, owner_id: int, name: str, description: str) -> Dict:
        now = _now_iso()
        with self.db.connect() as conn:
            cur = conn.execute(
                "INSERT INTO projects (owner_id, name, description, created_at) VALUES (?, ?, ?, ?)",
                (owner_id, name.strip(), description.strip(), now),
            )
            pid = cur.lastrowid
            self._log_audit(conn, owner_id, "project.created", f"project:{pid}", now)
        return {"id": pid, "owner_id": owner_id, "name": name.strip(), "description": description.strip(), "created_at": now}

    def list_projects(self, owner_id: int) -> List[Dict]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM projects WHERE owner_id = ? ORDER BY id DESC",
                (owner_id,),
            ).fetchall()
        return [dict(r) for r in rows]

    def get_project(self, project_id: int, owner_id: int) -> Optional[Dict]:
        with self.db.connect() as conn:
            row = conn.execute(
                "SELECT * FROM projects WHERE id = ? AND owner_id = ?",
                (project_id, owner_id),
            ).fetchone()
        return dict(row) if row else None

    def create_task(self, owner_id: int, project_id: int, title: str, priority: str, status: str) -> Optional[Dict]:
        if not self.get_project(project_id, owner_id):
            return None
        now = _now_iso()
        with self.db.connect() as conn:
            cur = conn.execute(
                "INSERT INTO tasks (project_id, owner_id, title, status, priority, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (project_id, owner_id, title.strip(), status, priority, now, now),
            )
            tid = cur.lastrowid
            self._log_audit(conn, owner_id, "task.created", f"task:{tid}", now)
        return {
            "id": tid, "project_id": project_id, "owner_id": owner_id,
            "title": title.strip(), "status": status, "priority": priority,
            "created_at": now, "updated_at": now,
        }

    def list_tasks(
        self, owner_id: int, status: str = "", priority: str = "", limit: int = 20, offset: int = 0
    ) -> Dict:
        clauses = ["owner_id = ?"]
        params: list = [owner_id]
        if status:
            clauses.append("status = ?")
            params.append(status)
        if priority:
            clauses.append("priority = ?")
            params.append(priority)
        where_sql = " AND ".join(clauses)
        with self.db.connect() as conn:
            total = conn.execute(f"SELECT COUNT(*) FROM tasks WHERE {where_sql}", params).fetchone()[0]
            rows = conn.execute(
                f"SELECT * FROM tasks WHERE {where_sql} ORDER BY id DESC LIMIT ? OFFSET ?",
                params + [limit, offset],
            ).fetchall()
        return {"total": int(total), "limit": limit, "offset": offset, "items": [dict(r) for r in rows]}

    def update_task(self, task_id: int, owner_id: int, updates: Dict) -> Optional[Dict]:
        if not updates:
            return None
        now = _now_iso()
        fields = [f"{k} = ?" for k in updates] + ["updated_at = ?"]
        values = list(updates.values()) + [now, task_id, owner_id]
        with self.db.connect() as conn:
            cur = conn.execute(
                f"UPDATE tasks SET {', '.join(fields)} WHERE id = ? AND owner_id = ?",
                values,
            )
            if cur.rowcount == 0:
                return None
            row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            self._log_audit(conn, owner_id, "task.updated", f"task:{task_id}", now)
        return dict(row)

    def delete_task(self, task_id: int, owner_id: int) -> bool:
        now = _now_iso()
        with self.db.connect() as conn:
            cur = conn.execute("DELETE FROM tasks WHERE id = ? AND owner_id = ?", (task_id, owner_id))
            if cur.rowcount == 0:
                return False
            self._log_audit(conn, owner_id, "task.deleted", f"task:{task_id}", now)
        return True

    def list_audit_logs(self, user_id: int, limit: int = 25) -> List[Dict]:
        with self.db.connect() as conn:
            rows = conn.execute(
                "SELECT * FROM audit_logs WHERE user_id = ? ORDER BY id DESC LIMIT ?",
                (user_id, limit),
            ).fetchall()
        return [dict(r) for r in rows]

    @staticmethod
    def _log_audit(conn: sqlite3.Connection, user_id: int, action: str, resource: str, ts: str) -> None:
        conn.execute(
            "INSERT INTO audit_logs (user_id, action, resource, created_at) VALUES (?, ?, ?, ?)",
            (user_id, action, resource, ts),
        )
