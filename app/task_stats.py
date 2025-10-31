def summarize_task_counts(items: list[dict]) -> dict:
    out = {'todo': 0, 'in_progress': 0, 'done': 0}
    for t in items:
        s = t.get('status', 'todo')
        if s in out:
            out[s] += 1
    return out
