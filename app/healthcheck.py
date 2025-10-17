def build_readiness(db_ok: bool) -> dict:
    return {'ready': bool(db_ok), 'database': 'up' if db_ok else 'down'}
