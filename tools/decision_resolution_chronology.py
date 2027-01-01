"""Portable decision-resolution chronology check (TIS semantic profile).

Checks represented instants, not the authenticity of their sources.
"""
import re
from datetime import datetime, timedelta

_TIMESTAMP = re.compile(
    r"([0-9]{4})-([0-9]{2})-([0-9]{2})[Tt]([0-9]{2}):([0-9]{2}):"
    r"([0-9]{2})(?:\.([0-9]+))?([Zz]|[+-][0-9]{2}:[0-9]{2})"
)


def instant(value):
    """Compare UTC seconds and exact decimal fractions without rounding."""
    if not isinstance(value, str) or not (match := _TIMESTAMP.fullmatch(value)):
        raise ValueError("invalid timestamp")
    year, month, day, hour, minute, second, fraction, offset = match.groups()
    local = datetime(*map(int, (year, month, day, hour, minute, second)))
    if offset.upper() != "Z":
        hours, minutes = int(offset[1:3]), int(offset[4:6])
        if hours > 23 or minutes > 59:
            raise ValueError("invalid offset")
        delta = timedelta(hours=hours, minutes=minutes)
        local = local - delta if offset[0] == "+" else local + delta
    return local, (fraction or "").rstrip("0")


def chronology_valid(record):
    """Return False for invalid, incomplete, or contradictory chronology."""
    try:
        condition = record["condition"]
        established = instant(condition["established_at"])
        observed = instant(record["observed_at"])
        if condition["state"] == "unresolved":
            return "resolved_at" not in condition and established <= observed
        if condition["state"] == "resolved":
            return established <= instant(condition["resolved_at"]) <= observed
        return False
    except (KeyError, TypeError, ValueError, OverflowError):
        return False
