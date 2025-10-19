ALLOWED_SORTS = {'id', 'created_at', 'updated_at', 'priority'}

def sanitize_sort_field(field: str) -> str:
    cleaned = (field or 'id').strip().lower()
    return cleaned if cleaned in ALLOWED_SORTS else 'id'
