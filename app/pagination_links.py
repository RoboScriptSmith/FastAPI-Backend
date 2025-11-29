def has_next_page(total: int, limit: int, offset: int) -> bool:
    return (offset + limit) < total
