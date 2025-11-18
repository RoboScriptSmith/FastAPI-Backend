def strip_internal_user_fields(user: dict) -> dict:
    return {k: v for k, v in user.items() if k != 'password_hash'}
