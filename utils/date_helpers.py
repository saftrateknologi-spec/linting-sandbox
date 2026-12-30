"""
Date utilities for the project.
"""
from datetime import datetime, timezone


def utcnow() -> datetime:
    """Return current UTC time as timezone-aware datetime."""
    return datetime.now(tz=timezone.utc)


def format_iso(dt: datetime) -> str:
    """Format datetime to ISO 8601 string."""
    return dt.isoformat()
