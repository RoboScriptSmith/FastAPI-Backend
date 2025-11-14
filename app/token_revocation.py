class RevocationList:
    def __init__(self):
        self._revoked = set()
    def revoke(self, token: str) -> None:
        self._revoked.add(token)
    def is_revoked(self, token: str) -> bool:
        return token in self._revoked
