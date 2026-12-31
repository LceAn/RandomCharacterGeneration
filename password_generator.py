from __future__ import annotations

import secrets
import string
from pathlib import Path


def generate_password(
    length: int = 16,
    *,
    include_uppercase: bool = True,
    include_symbols: bool = True,
    include_digits: bool = True,
    exclude_ambiguous: bool = False,
    exclude: str = "",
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
    remove = str.maketrans("", "", exclude + ("0O1lI" if exclude_ambiguous else ""))
    groups = [group.translate(remove) for group in groups]
    if not all(groups):
        raise ValueError("exclusions remove every option in an enabled character group")
    if length < len(groups):
        raise ValueError(f"length must be at least {len(groups)} for the selected character groups")

    chooser = secrets.SystemRandom()
    password = [chooser.choice(group) for group in groups]
    alphabet = "".join(groups)
    password.extend(chooser.choice(alphabet) for _ in range(length - len(password)))
    chooser.shuffle(password)
    return "".join(password)

def _validate_words(words: tuple[str, ...]) -> None:
    if len(set(words)) < 256 or len(set(words)) != len(words):
        raise ValueError("use at least 256 distinct words")
    if any(not word or not word.isprintable() or any(c.isspace() for c in word) for word in words):
        raise ValueError("use one printable word without spaces per line")


def load_words(path: Path) -> tuple[str, ...]:
    """Read a local UTF-8 word list once. Blank lines and duplicates add no weight."""
    with Path(path).open(encoding="utf-8-sig") as source:
        words = tuple(dict.fromkeys(line.strip() for line in source if line.strip()))
    _validate_words(words)
    return words


def phrase_factory(words: tuple[str, ...], count: int = 8, separator: str = "-"):
    """Validate once per batch, then independently draw each word with replacement."""
    _validate_words(words)
    if not 2 <= count <= 128:
        raise ValueError("word count must be between 2 and 128")
    if (len(separator) != 1 or not separator.isprintable()
            or any(separator in word for word in words)):
        raise ValueError("choose a single printable separator absent from the word list")

    def draw() -> str:
        return separator.join(secrets.choice(words) for _ in range(count))

    return draw


def generate_phrase(words: tuple[str, ...], count: int = 8, separator: str = "-") -> str:
    return phrase_factory(words, count, separator)()
