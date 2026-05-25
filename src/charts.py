"""Chart data helpers for Password Security Lab.

The desktop GUI renders charts with Matplotlib. This module keeps reusable data
preparation separate from the window code and deliberately avoids web UI
dependencies.
"""

from __future__ import annotations

import pandas as pd

from src.crack_time_estimator import SECONDS_PER_YEAR

STRENGTH_COLOR_MAP = {
    "Słabe": "#ef4444",
    "Średnie": "#f59e0b",
    "Silne": "#22c55e",
    "Bardzo silne": "#8b5cf6",
}


def password_length_combinations_data() -> pd.DataFrame:
    rows = []
    profiles = {
        "Tylko cyfry": 10,
        "Małe litery": 26,
        "Małe + duże litery": 52,
        "Litery + cyfry": 62,
        "Litery + cyfry + symbole": 94,
    }

    for label, charset_size in profiles.items():
        for length in range(4, 21):
            rows.append(
                {
                    "Długość": length,
                    "Liczba kombinacji": charset_size**length,
                    "Profil": label,
                    "Rozmiar alfabetu": charset_size,
                }
            )

    return pd.DataFrame(rows)


def crack_time_comparison_data(results: pd.DataFrame) -> pd.DataFrame:
    chart_data = results.copy()
    chart_data["Czas łamania (s)"] = chart_data["selected_attack_seconds"].clip(lower=1e-9)
    chart_data["Hasło"] = chart_data["password"]
    chart_data["Poziom"] = chart_data["strength_label"]
    return chart_data


def entropy_data(results: pd.DataFrame) -> pd.DataFrame:
    chart_data = results.copy()
    chart_data["Hasło"] = chart_data["password"]
    chart_data["Poziom"] = chart_data["strength_label"]
    return chart_data


def length_security_data(guesses_per_second: int) -> pd.DataFrame:
    rows = []
    for length in range(4, 21):
        seconds = 94**length / guesses_per_second
        rows.append(
            {
                "Długość": length,
                "Czas łamania (lata)": max(seconds / SECONDS_PER_YEAR, 1e-12),
            }
        )

    return pd.DataFrame(rows)
