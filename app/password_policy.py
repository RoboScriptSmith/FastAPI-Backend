def check_password_strength(pw: str) -> list[str]:
    issues = []
    if len(pw or '') < 8:
        issues.append('min_length_8')
    if not any(c.isdigit() for c in (pw or '')):
        issues.append('needs_digit')
    if not any(c.isupper() for c in (pw or '')):
        issues.append('needs_upper')
    return issues
