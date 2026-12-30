"""Input validation helpers used across the application."""

import re

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,32}$")


def validate_email(value: str) -> bool:
    """Return True if *value* looks like a syntactically valid email address."""
    if not value or not isinstance(value, str):
        return False
    return bool(_EMAIL_RE.match(value.strip()))


def validate_username(value: str) -> bool:
    """Return True if *value* is a valid username (3-32 alphanumeric/underscore chars)."""
    if not value or not isinstance(value, str):
        return False
    return bool(_USERNAME_RE.match(value.strip()))


def normalize_whitespace(value: str) -> str:
    """Collapse runs of whitespace to a single space and trim ends."""
    return " ".join(value.split())
