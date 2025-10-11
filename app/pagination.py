def clamp_pagination(limit: int, offset: int, max_limit: int = 100) -> tuple[int, int]:
    return max(1, min(max_limit, int(limit))), max(0, int(offset))
