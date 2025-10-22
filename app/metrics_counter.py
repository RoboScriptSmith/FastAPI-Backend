from collections import Counter

class RequestMetrics:
    def __init__(self):
        self.counts = Counter()
    def inc(self, route: str, status: int):
        self.counts[(route, status)] += 1
    def snapshot(self) -> dict:
        return {f'{r}:{s}': c for (r, s), c in self.counts.items()}
