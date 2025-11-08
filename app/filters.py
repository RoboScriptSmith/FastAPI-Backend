def build_task_filter(status: str = '', priority: str = '') -> dict:
    out = {}
    if status in {'todo', 'in_progress', 'done'}:
        out['status'] = status
    if priority in {'low', 'medium', 'high'}:
        out['priority'] = priority
    return out
