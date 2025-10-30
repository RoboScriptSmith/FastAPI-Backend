def mask_email(email: str) -> str:
    if '@' not in (email or ''):
        return '***'
    local, dom = email.split('@', 1)
    return f"{local[:2]}***@{dom}"
