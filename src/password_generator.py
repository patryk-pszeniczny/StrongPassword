"""Secure password generation using the secrets module."""

from __future__ import annotations

import secrets
import string

SIMILAR_CHARACTERS = "O0l1I"
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/|"


def generate_password(
    length: int = 16,
    use_lowercase: bool = True,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    exclude_similar: bool = True,
) -> str:
    """Generate one password and include each selected character class when possible."""
    if length < 4 or length > 64:
        raise ValueError("Password length must be between 4 and 64 characters")

    categories = _build_categories(
        use_lowercase=use_lowercase,
        use_uppercase=use_uppercase,
        use_digits=use_digits,
        use_symbols=use_symbols,
        exclude_similar=exclude_similar,
    )
    if not categories:
        raise ValueError("Select at least one character type")

    all_characters = "".join(categories)
    password_characters: list[str] = []

    if length >= len(categories):
        password_characters.extend(secrets.choice(category) for category in categories)

    remaining = length - len(password_characters)
    password_characters.extend(secrets.choice(all_characters) for _ in range(remaining))

    secrets.SystemRandom().shuffle(password_characters)
    return "".join(password_characters)


def generate_passwords(
    count: int,
    length: int = 16,
    use_lowercase: bool = True,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    exclude_similar: bool = True,
) -> list[str]:
    """Generate a list of passwords with identical settings."""
    if count < 1 or count > 50:
        raise ValueError("Password count must be between 1 and 50")

    return [
        generate_password(
            length=length,
            use_lowercase=use_lowercase,
            use_uppercase=use_uppercase,
            use_digits=use_digits,
            use_symbols=use_symbols,
            exclude_similar=exclude_similar,
        )
        for _ in range(count)
    ]


def _build_categories(
    use_lowercase: bool,
    use_uppercase: bool,
    use_digits: bool,
    use_symbols: bool,
    exclude_similar: bool,
) -> list[str]:
    raw_categories = [
        string.ascii_lowercase if use_lowercase else "",
        string.ascii_uppercase if use_uppercase else "",
        string.digits if use_digits else "",
        SYMBOLS if use_symbols else "",
    ]

    if not exclude_similar:
        return [category for category in raw_categories if category]

    translation = str.maketrans("", "", SIMILAR_CHARACTERS)
    return [category.translate(translation) for category in raw_categories if category.translate(translation)]

