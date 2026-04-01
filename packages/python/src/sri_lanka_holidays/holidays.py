import json
from datetime import date as Date
from importlib.resources import files
from typing import Literal

Locale = Literal["en", "si", "ta"]


def _load(year: int) -> list[dict]:
    path = files("sri_lanka_holidays.data").joinpath(f"{year}.json")
    return json.loads(path.read_text(encoding="utf-8"))


def get_mercantile_holidays(year: int | None = None) -> list[dict]:
    """Return all mercantile holidays for the given year (defaults to current year)."""
    y = year or Date.today().year
    return [h for h in _load(y) if "mercantile" in h["type"]]


def is_mercantile_holiday(d: Date | str) -> bool:
    """Check if a given date is a mercantile holiday."""
    if isinstance(d, str):
        d = Date.fromisoformat(d)
    holidays = get_mercantile_holidays(d.year)
    return any(h["date"] == d.isoformat() for h in holidays)


def get_holiday_name(d: Date | str, locale: Locale = "en") -> str | None:
    """Get the holiday name for a date in the specified locale, or None if not a holiday."""
    if isinstance(d, str):
        d = Date.fromisoformat(d)
    holidays = get_mercantile_holidays(d.year)
    match = next((h for h in holidays if h["date"] == d.isoformat()), None)
    return match["name"][locale] if match else None
