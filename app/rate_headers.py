def format_rate_headers(limit: int, remaining: int, reset_sec: int) -> dict[str, str]:
    return {'X-RateLimit-Limit': str(limit), 'X-RateLimit-Remaining': str(max(0, remaining)), 'X-RateLimit-Reset': str(reset_sec)}
