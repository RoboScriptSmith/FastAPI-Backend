def extract_bearer_token(header_val: str) -> str:
    if not (header_val or '').startswith('Bearer '):
        return ''
    return header_val.split(' ', 1)[1].strip()
