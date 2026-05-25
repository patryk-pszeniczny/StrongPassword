"""Utilities for educational brute-force time estimation."""

from __future__ import annotations

import math

SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 60 * SECONDS_PER_MINUTE
SECONDS_PER_DAY = 24 * SECONDS_PER_HOUR
SECONDS_PER_MONTH = 30.4375 * SECONDS_PER_DAY
SECONDS_PER_YEAR = 365.25 * SECONDS_PER_DAY


def estimate_crack_time_seconds(combinations: int, guesses_per_second: int) -> float:
    """Return worst-case brute-force time in seconds."""
    if combinations <= 0:
        return 0.0
    if guesses_per_second <= 0:
        raise ValueError("guesses_per_second must be greater than zero")
    return combinations / guesses_per_second


def estimate_average_crack_time_seconds(combinations: int, guesses_per_second: int) -> float:
    """Return average-case brute-force time in seconds."""
    return estimate_crack_time_seconds(combinations, guesses_per_second) / 2


def format_duration(seconds: float, display_unit: str = "automatycznie") -> str:
    """Format a duration for a Polish educational UI."""
    if math.isinf(seconds):
        return "praktycznie nieskończony"
    if seconds <= 0:
        return "0 sekund"

    normalized_unit = display_unit.strip().lower()
    if normalized_unit not in {
        "sekundy",
        "minuty",
        "godziny",
        "dni",
        "lata",
        "automatycznie",
    }:
        normalized_unit = "automatycznie"

    if normalized_unit != "automatycznie":
        return _format_fixed_unit(seconds, normalized_unit)

    if seconds < 1:
        return "< 1 sekunda"
    if seconds < SECONDS_PER_MINUTE:
        return f"{seconds:.1f} sekund" if seconds < 10 else f"{seconds:.0f} sekund"
    if seconds < SECONDS_PER_HOUR:
        return f"{seconds / SECONDS_PER_MINUTE:.1f} minut"
    if seconds < SECONDS_PER_DAY:
        return f"{seconds / SECONDS_PER_HOUR:.1f} godzin"
    if seconds < SECONDS_PER_MONTH:
        return f"{seconds / SECONDS_PER_DAY:.1f} dni"
    if seconds < SECONDS_PER_YEAR:
        return f"{seconds / SECONDS_PER_MONTH:.1f} mies."

    years = seconds / SECONDS_PER_YEAR
    if years < 1_000:
        return f"{years:.1f} lat"
    if years < 1_000_000:
        return f"{years / 1_000:.1f} tys. lat"
    if years < 1_000_000_000:
        return f"{years / 1_000_000:.1f} mln lat"
    return f"{years / 1_000_000_000:.1f} mld lat"


def _format_fixed_unit(seconds: float, unit: str) -> str:
    divisors = {
        "sekundy": (1, "s"),
        "minuty": (SECONDS_PER_MINUTE, "min"),
        "godziny": (SECONDS_PER_HOUR, "h"),
        "dni": (SECONDS_PER_DAY, "dni"),
        "lata": (SECONDS_PER_YEAR, "lat"),
    }
    divisor, suffix = divisors[unit]
    value = seconds / divisor
    if value < 0.01:
        return f"{value:.2e} {suffix}"
    if value < 10:
        return f"{value:.2f} {suffix}"
    if value < 1_000_000:
        return f"{value:,.1f} {suffix}".replace(",", " ")
    return f"{value:.2e} {suffix}"
