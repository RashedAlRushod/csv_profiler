def slugify(text: str) -> str:
    """Turn 'Report Name' -> 'report name' ."""
    return text.strip().lower().replace(" ", "-")