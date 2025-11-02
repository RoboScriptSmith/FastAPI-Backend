class IdempotencyCache:
    def __init__(self):
        self._seen = {}
    def get_or_store(self, key: str, fn):
        if key not in self._seen:
            self._seen[key] = fn()
        return self._seen[key]
