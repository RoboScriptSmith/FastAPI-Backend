"""Application settings for FastAPI-Backend."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    app_name: str = "FastAPI-Backend"
    app_env: str = "development"
    jwt_secret: str = "local-dev-signing-key-change-me"
    token_ttl_seconds: int = 3600
    database_path: str = "./data/fastapi_backend.db"
    rate_limit_requests: int = 120
    rate_limit_window_sec: int = 60


def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "FastAPI-Backend"),
        app_env=os.getenv("APP_ENV", "development"),
        jwt_secret=os.getenv("JWT_SECRET", "local-dev-signing-key-change-me"),
        token_ttl_seconds=max(60, int(os.getenv("TOKEN_TTL_SECONDS", "3600"))),
        database_path=os.getenv("DATABASE_PATH", "./data/fastapi_backend.db"),
        rate_limit_requests=max(5, int(os.getenv("RATE_LIMIT_REQUESTS", "120"))),
        rate_limit_window_sec=max(1, int(os.getenv("RATE_LIMIT_WINDOW_SEC", "60"))),
    )
