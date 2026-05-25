"""Password strength analysis for the Password Security Lab app."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass

COMMON_PATTERNS = [
    "123",
    "123456",
    "qwerty",
    "password",
    "admin",
    "student",
    "haslo",
    "login",
    "abc",
    "111",
    "000",
]


@dataclass(frozen=True)
class PasswordAnalysisResult:
    password: str
    length: int
    charset_size: int
    combinations: int
    entropy_bits: float
    score: int
    strength_label: str
    warnings: list[str]
    suggestions: list[str]


def calculate_charset_size(password: str) -> int:
    """Estimate the searched alphabet size from character classes in the password."""
    if not password:
        return 0

    charset_size = 0
    if any(character.islower() for character in password):
        charset_size += 26
    if any(character.isupper() for character in password):
        charset_size += 26
    if any(character.isdigit() for character in password):
        charset_size += 10
    if any(not character.isalnum() for character in password):
        charset_size += 32
    return charset_size


def calculate_combinations(charset_size: int, length: int) -> int:
    """Calculate charset_size ** password_length."""
    if charset_size <= 0 or length <= 0:
        return 0
    return charset_size**length


def calculate_entropy_bits(charset_size: int, length: int) -> float:
    """Calculate password entropy in bits."""
    if charset_size <= 0 or length <= 0:
        return 0.0
    return length * math.log2(charset_size)


def analyze_password(password: str) -> PasswordAnalysisResult:
    """Analyze password strength and return a dataclass result."""
    length = len(password)
    charset_size = calculate_charset_size(password)
    combinations = calculate_combinations(charset_size, length)
    entropy_bits = calculate_entropy_bits(charset_size, length)

    warnings = _collect_warnings(password)
    suggestions = _collect_suggestions(password, warnings)
    score = _calculate_score(password, entropy_bits, warnings)
    strength_label = _strength_label(score)

    return PasswordAnalysisResult(
        password=password,
        length=length,
        charset_size=charset_size,
        combinations=combinations,
        entropy_bits=entropy_bits,
        score=score,
        strength_label=strength_label,
        warnings=warnings,
        suggestions=suggestions,
    )


def _collect_warnings(password: str) -> list[str]:
    if not password:
        return ["Hasło jest puste."]

    lowered = password.lower()
    normalized = _normalize_for_pattern_detection(password)
    warnings: list[str] = []

    if len(password) < 8:
        warnings.append("Hasło jest zbyt krótkie.")
    if password.isdigit():
        warnings.append("Hasło składa się tylko z cyfr.")
    if password.isalpha():
        warnings.append("Hasło składa się tylko z liter.")

    matched_patterns = [
        pattern
        for pattern in COMMON_PATTERNS
        if pattern in lowered or pattern in normalized
    ]
    if matched_patterns:
        warnings.append("Hasło zawiera popularny słaby wzorzec: " + ", ".join(sorted(set(matched_patterns))) + ".")

    if re.search(r"(.)\1{2,}", password):
        warnings.append("Hasło zawiera powtarzalne znaki.")
    if re.search(r"(?:19|20)\d{2}", password):
        warnings.append("Hasło zawiera rok z zakresu 1900-2099.")
    if re.fullmatch(r"[A-Za-zĄĆĘŁŃÓŚŹŻąćęłńóśźż]{3,}(?:19|20)\d{2}[^\w\s]*", password):
        warnings.append("Hasło wygląda jak imię lub słowo połączone z rokiem.")

    return warnings


def _collect_suggestions(password: str, warnings: list[str]) -> list[str]:
    suggestions: list[str] = []
    has_lowercase = any(character.islower() for character in password)
    has_uppercase = any(character.isupper() for character in password)
    has_digit = any(character.isdigit() for character in password)
    has_symbol = any(not character.isalnum() for character in password)

    if len(password) < 12:
        suggestions.append("Zwiększ długość hasła do minimum 12 znaków.")
    if not has_digit:
        suggestions.append("Dodaj cyfry.")
    if not has_uppercase:
        suggestions.append("Dodaj duże litery.")
    if not has_symbol:
        suggestions.append("Dodaj znaki specjalne.")
    if any("popularny" in warning for warning in warnings):
        suggestions.append("Unikaj popularnych fraz.")
    if any("rok" in warning.lower() for warning in warnings):
        suggestions.append("Nie używaj roku ani daty w haśle.")
    if not has_lowercase and password:
        suggestions.append("Dodaj małe litery.")
    if len(password) < 16 or warnings:
        suggestions.append("Rozważ użycie menedżera haseł.")

    return _deduplicate(suggestions)


def _calculate_score(password: str, entropy_bits: float, warnings: list[str]) -> int:
    length = len(password)
    score = _length_points(length)
    score += _diversity_points(password)
    score += _entropy_points(entropy_bits)

    if any("popularny" in warning for warning in warnings):
        score -= 22
    if any("rok" in warning.lower() for warning in warnings):
        score -= 15
    if any("powtarzalne" in warning for warning in warnings):
        score -= 12
    if password.isdigit():
        score -= 18
    if password.isalpha():
        score -= 12
    if length < 8:
        score -= 12
    if any("imię" in warning or "słowo" in warning for warning in warnings):
        score -= 10

    return max(0, min(100, score))


def _length_points(length: int) -> int:
    if length < 6:
        return 0
    if length <= 8:
        return 10
    if length <= 11:
        return 20
    if length <= 15:
        return 32
    return 40


def _diversity_points(password: str) -> int:
    classes = [
        any(character.islower() for character in password),
        any(character.isupper() for character in password),
        any(character.isdigit() for character in password),
        any(not character.isalnum() for character in password),
    ]
    return sum(classes) * 10


def _entropy_points(entropy_bits: float) -> int:
    if entropy_bits < 30:
        return 5
    if entropy_bits < 50:
        return 15
    if entropy_bits < 80:
        return 28
    return 35


def _strength_label(score: int) -> str:
    if score <= 29:
        return "Słabe"
    if score <= 59:
        return "Średnie"
    if score <= 79:
        return "Silne"
    return "Bardzo silne"


def _normalize_for_pattern_detection(password: str) -> str:
    translation = str.maketrans(
        {
            "@": "a",
            "4": "a",
            "0": "o",
            "$": "s",
            "5": "s",
            "1": "l",
            "!": "i",
            "3": "e",
        }
    )
    return password.lower().translate(translation)


def _deduplicate(items: list[str]) -> list[str]:
    return list(dict.fromkeys(items))
