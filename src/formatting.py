"""Small formatting helpers for the desktop presentation UI."""

from __future__ import annotations

import html

STRENGTH_COLORS = {
    "Słabe": "#dc2626",
    "Średnie": "#d97706",
    "Silne": "#16a34a",
    "Bardzo silne": "#2563eb",
}


def get_strength_color(label: str) -> str:
    return STRENGTH_COLORS.get(label, "#2563eb")


def format_large_int(value: int) -> str:
    if value == 0:
        return "0"
    if value < 1_000_000:
        return f"{value:,}".replace(",", " ")
    return f"{value:.3e}"


def strength_badge(label: str) -> str:
    safe_label = html.escape(label)
    color = get_strength_color(label)
    return f'<span class="strength-badge" style="background:{color};">{safe_label}</span>'


def metric_card(title: str, value: str, caption: str = "") -> str:
    safe_title = html.escape(title)
    safe_value = html.escape(value)
    safe_caption = html.escape(caption)
    return (
        '<div class="metric-card">'
        f'<div class="metric-title">{safe_title}</div>'
        f'<div class="metric-value">{safe_value}</div>'
        f'<div class="metric-caption">{safe_caption}</div>'
        "</div>"
    )


def compact_password(password: str, max_length: int = 18) -> str:
    if len(password) <= max_length:
        return password
    return password[: max_length - 1] + "..."
