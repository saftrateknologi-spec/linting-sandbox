"""
String utility helpers.
"""

def sanitize_input(value: str) -> str:
    """Remove leading/trailing whitespace and null bytes."""
    if not isinstance(value, str):
        raise TypeError("Expected str")
    return value.strip().replace("\x00", "")


def truncate(value: str, max_len: int = 256) -> str:
    """Truncate string to max_len characters."""
    return value[:max_len]
