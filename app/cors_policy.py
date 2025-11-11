def is_origin_allowed(origin: str, allowlist: list[str]) -> bool:
    return '*' in allowlist or (origin or '').rstrip('/') in [o.rstrip('/') for o in allowlist]
