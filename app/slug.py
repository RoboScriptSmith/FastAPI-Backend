import re

def slugify(text: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', (text or '').strip().lower()).strip('-') or 'item'
