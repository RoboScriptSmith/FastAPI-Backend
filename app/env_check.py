from app.config import Settings

def is_production_secret_configured(cfg: Settings) -> bool:
    return cfg.app_env != 'production' or 'change-me' not in cfg.jwt_secret
