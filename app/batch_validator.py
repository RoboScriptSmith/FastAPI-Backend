def partition_valid_ids(raw_ids: list) -> tuple[list[int], list]:
    valid, invalid = [], []
    for val in raw_ids:
        if isinstance(val, int) and val > 0:
            valid.append(val)
        else:
            invalid.append(val)
    return valid, invalid
