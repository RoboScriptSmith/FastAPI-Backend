import random

def backoff_with_jitter(attempt: int, base: float = 0.2, seed: int | None = None) -> float:
    rng = random.Random(seed)
    return round(base * (2 ** max(0, attempt)) + rng.uniform(0.0, base), 4)
