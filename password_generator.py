from __future__ import annotations

import secrets
import string


def generate_password(
    length: int = 16,
    *,
    include_uppercase: bool = True,
    include_symbols: bool = True,
    include_digits: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    """Generate a cryptographically secure password with the selected groups."""
    if length < 1:
        raise ValueError("length must be at least 1")

    groups = [string.ascii_lowercase]
    if include_uppercase:
        groups.append(string.ascii_uppercase)
    if include_digits:
        groups.append(string.digits)
    if include_symbols:
        groups.append(string.punctuation)
    if exclude_ambiguous:
        remove = str.maketrans("", "", "0O1lI")
        groups = [group.translate(remove) for group in groups]
    if length < len(groups):
        raise ValueError(f"length must be at least {len(groups)} for the selected character groups")

    chooser = secrets.SystemRandom()
    password = [chooser.choice(group) for group in groups]
    alphabet = "".join(groups)
    password.extend(chooser.choice(alphabet) for _ in range(length - len(password)))
    chooser.shuffle(password)
    return "".join(password)
