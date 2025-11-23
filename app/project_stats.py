def completion_rate(tasks: list[dict]) -> float:
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.get('status') == 'done')
    return round((done / len(tasks)) * 100.0, 2)
