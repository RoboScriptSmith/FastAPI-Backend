PRIORITY_ORDER = {'high': 3, 'medium': 2, 'low': 1}

def sort_tasks_by_priority(tasks: list[dict]) -> list[dict]:
    return sorted(tasks, key=lambda t: PRIORITY_ORDER.get(t.get('priority', 'low'), 0), reverse=True)
