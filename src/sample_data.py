"""Demonstration passwords and table builders."""

from __future__ import annotations

import pandas as pd

from src.crack_time_estimator import estimate_crack_time_seconds, format_duration
from src.formatting import format_large_int
from src.password_analyzer import analyze_password

SAMPLE_PASSWORDS = [
    "123456",
    "password",
    "qwerty123",
    "student123",
    "Kasia2024",
    "Admin2024!",
    "Matura2026!",
    "P@ssw0rd!",
    "xQ9!vP2#Lm8@",
    "vR8#kL2!zP9$qW4@",
]

ATTACK_SPEEDS = {
    "1 mln prób/s": 1_000_000,
    "1 mld prób/s": 1_000_000_000,
    "100 mld prób/s": 100_000_000_000,
}


def build_sample_results(guesses_per_second: int, display_unit: str = "automatycznie") -> pd.DataFrame:
    rows: list[dict[str, object]] = []

    for password in SAMPLE_PASSWORDS:
        result = analyze_password(password)
        selected_seconds = estimate_crack_time_seconds(result.combinations, guesses_per_second)

        row: dict[str, object] = {
            "password": password,
            "length": result.length,
            "charset_size": result.charset_size,
            "combinations": result.combinations,
            "combinations_label": format_large_int(result.combinations),
            "entropy_bits": round(result.entropy_bits, 2),
            "score": result.score,
            "strength_label": result.strength_label,
            "selected_attack_seconds": selected_seconds,
            "selected_attack_time": format_duration(selected_seconds, display_unit),
        }

        for speed_label, speed in ATTACK_SPEEDS.items():
            seconds = estimate_crack_time_seconds(result.combinations, speed)
            row[f"time_{speed}"] = format_duration(seconds, display_unit)
            row[f"seconds_{speed}"] = seconds
            row[f"time_label_{speed_label}"] = format_duration(seconds, display_unit)

        rows.append(row)

    return pd.DataFrame(rows)


def public_results_table(results: pd.DataFrame) -> pd.DataFrame:
    return results[
        [
            "password",
            "length",
            "charset_size",
            "combinations_label",
            "entropy_bits",
            "score",
            "strength_label",
            "time_label_1 mln prób/s",
            "time_label_1 mld prób/s",
            "time_label_100 mld prób/s",
        ]
    ].rename(
        columns={
            "password": "Hasło",
            "length": "Długość",
            "charset_size": "Rozmiar alfabetu",
            "combinations_label": "Liczba kombinacji",
            "entropy_bits": "Entropia (bity)",
            "score": "Ocena",
            "strength_label": "Poziom siły",
            "time_label_1 mln prób/s": "Czas przy 1 mln prób/s",
            "time_label_1 mld prób/s": "Czas przy 1 mld prób/s",
            "time_label_100 mld prób/s": "Czas przy 100 mld prób/s",
        }
    )
