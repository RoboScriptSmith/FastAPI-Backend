def format_audit_event(evt: dict) -> str:
    return f"[{evt.get('created_at', '')}] user={evt.get('user_id')} {evt.get('action')} -> {evt.get('resource')}"
