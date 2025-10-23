ROLE_PERMS = {'admin': {'read', 'write', 'delete'}, 'member': {'read', 'write'}, 'viewer': {'read'}}

def has_permission(role: str, action: str) -> bool:
    return action in ROLE_PERMS.get((role or '').lower(), set())
