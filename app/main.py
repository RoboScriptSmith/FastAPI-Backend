"""FastAPI application factory assembling auth, projects, tasks, and middleware."""

import time
from typing import Optional
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import Settings, get_settings
from app.database import Database
from app.middleware import SlidingWindowRateLimiter, new_request_id
from app.repositories import BackendRepository
from app.schemas import (
    PaginatedTasks,
    ProjectCreate,
    TaskCreate,
    TaskUpdate,
    TokenResponse,
    UserLogin,
    UserRegister,
)
from app.security import create_access_token, decode_access_token, hash_password, verify_password


def create_app(settings: Optional[Settings] = None) -> FastAPI:
    cfg = settings or get_settings()
    db = Database(cfg.database_path)
    repo = BackendRepository(db)
    limiter = SlidingWindowRateLimiter(cfg.rate_limit_requests, cfg.rate_limit_window_sec)

    app = FastAPI(title=cfg.app_name, version="1.0.0", description="Multi-tenant FastAPI task & project backend.")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.middleware("http")
    async def attach_observability_and_rate_limit(request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        if not limiter.allow(client_ip):
            return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded."})
        req_id = request.headers.get("X-Request-ID") or new_request_id()
        start = time.perf_counter()
        response = await call_next(request)
        response.headers["X-Request-ID"] = req_id
        response.headers["X-Process-Time-Ms"] = f"{(time.perf_counter() - start) * 1000.0:.2f}"
        return response

    def get_current_user(authorization: str = Header(default="")) -> dict:
        if not authorization.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Missing Bearer token.")
        token = authorization.split(" ", 1)[1].strip()
        try:
            claims = decode_access_token(token, cfg.jwt_secret)
        except ValueError as exc:
            raise HTTPException(status_code=401, detail=str(exc)) from exc
        user = repo.get_user_by_email(claims["sub"])
        if not user:
            raise HTTPException(status_code=401, detail="Account not found.")
        return user

    @app.get("/health")
    def health():
        return {"status": "ok", "version": "1.0.0", "env": cfg.app_env}

    @app.get("/ready")
    def ready():
        return {"ready": True}

    @app.post("/api/v1/auth/register", status_code=201)
    def register(payload: UserRegister):
        user = repo.create_user(payload.email, payload.full_name, hash_password(payload.password))
        if not user:
            raise HTTPException(status_code=409, detail="Email already registered.")
        return user

    @app.post("/api/v1/auth/login", response_model=TokenResponse)
    def login(payload: UserLogin):
        user = repo.get_user_by_email(payload.email)
        if not user or not verify_password(payload.password, user["password_hash"]):
            raise HTTPException(status_code=401, detail="Invalid email or password.")
        token = create_access_token(user["email"], user["id"], cfg.jwt_secret, cfg.token_ttl_seconds)
        return TokenResponse(access_token=token, expires_in=cfg.token_ttl_seconds)

    @app.get("/api/v1/auth/me")
    def me(current_user: dict = Depends(get_current_user)):
        return {"id": current_user["id"], "email": current_user["email"], "full_name": current_user["full_name"]}

    @app.post("/api/v1/projects", status_code=201)
    def create_project(payload: ProjectCreate, current_user: dict = Depends(get_current_user)):
        return repo.create_project(current_user["id"], payload.name, payload.description)

    @app.get("/api/v1/projects")
    def list_projects(current_user: dict = Depends(get_current_user)):
        return {"projects": repo.list_projects(current_user["id"])}

    @app.post("/api/v1/tasks", status_code=201)
    def create_task(payload: TaskCreate, current_user: dict = Depends(get_current_user)):
        created = repo.create_task(current_user["id"], payload.project_id, payload.title, payload.priority, payload.status)
        if not created:
            raise HTTPException(status_code=404, detail="Project not found for this user.")
        return created

    @app.get("/api/v1/tasks", response_model=PaginatedTasks)
    def list_tasks(
        status: str = "",
        priority: str = "",
        limit: int = 20,
        offset: int = 0,
        current_user: dict = Depends(get_current_user),
    ):
        return repo.list_tasks(current_user["id"], status=status, priority=priority, limit=limit, offset=offset)

    @app.patch("/api/v1/tasks/{task_id}")
    def patch_task(task_id: int, payload: TaskUpdate, current_user: dict = Depends(get_current_user)):
        updates = {k: v for k, v in payload.model_dump().items() if v is not None}
        if not updates:
            raise HTTPException(status_code=400, detail="No update fields supplied.")
        updated = repo.update_task(task_id, current_user["id"], updates)
        if not updated:
            raise HTTPException(status_code=404, detail="Task not found.")
        return updated

    @app.delete("/api/v1/tasks/{task_id}")
    def delete_task(task_id: int, current_user: dict = Depends(get_current_user)):
        if not repo.delete_task(task_id, current_user["id"]):
            raise HTTPException(status_code=404, detail="Task not found.")
        return {"deleted": True, "id": task_id}

    @app.get("/api/v1/audit")
    def audit(limit: int = 25, current_user: dict = Depends(get_current_user)):
        return {"events": repo.list_audit_logs(current_user["id"], limit=limit)}

    return app


app = create_app()
