def backoff_delay(attempt: int, base: float = 0.25, cap: float = 10.0) -> float:
    return min(cap, base * (2 ** max(0, attempt)))
