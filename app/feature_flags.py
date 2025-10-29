class FeatureFlags:
    def __init__(self, flags: dict | None = None):
        self._flags = dict(flags or {})
    def is_enabled(self, name: str) -> bool:
        return bool(self._flags.get(name, False))
