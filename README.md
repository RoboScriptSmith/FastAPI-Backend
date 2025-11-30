# FastAPI-Backend

A clean, production-patterned **FastAPI** backend featuring PBKDF2 password hashing, HS256 JWT bearer authentication, multi-tenant project/task isolation in SQLite, audit logging, sliding-window rate limiting, and ASGI test coverage.

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
python -m unittest discover -s tests -v
```

---
Release Version: `1.0.0`
