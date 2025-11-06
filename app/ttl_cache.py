import time

class TTLCache:
    def __init__(self, ttl: float = 60.0):
        self.ttl, self._data = ttl, {}
    def set(self, k: str, v, now: float | None = None):
        t = time.monotonic() if now is None else now
        self._data[k] = (v, t + self.ttl)
    def get(self, k: str, now: float | None = None):
        t = time.monotonic() if now is None else now
        item = self._data.get(k)
        if not item or t > item[1]:
            return None
        return item[0]
