"""Store-date configuration; model configuration is a remaining setup task."""

import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv


def store_today() -> str:
    """Return the assigned store date, allowing an explicit environment value."""
    load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)
    value = os.environ.get("STORE_TODAY", "2026-12-21").strip()
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("STORE_TODAY must be a valid date in YYYY-MM-DD format.") from None
    if parsed.isoformat() != value:
        raise ValueError("STORE_TODAY must be a valid date in YYYY-MM-DD format.")
    return value
