# RandomCharacterGeneration

> Cryptographically secure random passwords from the command line, a Tkinter window, or a Python import.

[![CI](https://github.com/LceAn/RandomCharacterGeneration/actions/workflows/test.yml/badge.svg)](https://github.com/LceAn/RandomCharacterGeneration/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3-3776ab.svg)

English · [简体中文](README.zh-CN.md)

A small password and random-string generator written in pure Python. The command line and Tkinter window share one local generator using Python’s `secrets` module.

## Local passphrases and character policies

Run `python PassRandom.py --wordlist words.txt --words 8 --separator . -n 3` or choose the second tab in the window. Supply a UTF-8 file with one printable word per line and at least 256 distinct entries. Duplicates and blank lines are ignored. Each pick is independent so words can repeat. Select 2–128 words and a single printable separator absent from the list. Nothing is uploaded. The minimum list size is a format check, not a strength rating.

In character mode, `--exclude "=/+"` removes specific characters without dropping any required group. Changing a setting clears the old result in the window. Clear affects the displayed result only. Copy sends the result to the system clipboard.

## Features

- Uses `secrets.SystemRandom` (the operating system's cryptographically secure random source), not `random`.
- Guarantees that every enabled character group appears at least once in the result, then shuffles the characters.
- Lowercase ASCII letters are always included; uppercase letters, digits and punctuation (`string.punctuation`) can each be turned off.
- Command-line options for length, number of passwords and excluded character groups.
- Tkinter GUI with a length field, three character-group checkboxes, an optional filter for similar characters, and Generate / Copy buttons. The interface labels are currently in Chinese.
- Importable `generate_password()` function with keyword-only switches; also supports lowercase-only strings by disabling every other group.
- Zero third-party dependencies: only the Python 3 standard library and `tkinter` for the GUI.

## Quick Start

Requires Python 3 (CI runs Python 3.12). There is nothing to install or configure.

```bash
git clone https://github.com/LceAn/RandomCharacterGeneration.git
cd RandomCharacterGeneration
python PassRandom.py
```

For the GUI, `tkinter` must be available in your Python installation (it ships with official Windows and macOS installers; some Linux distributions package it separately).

## Usage

### Command line

```bash
python PassRandom.py
python PassRandom.py --length 24 --count 5
python PassRandom.py --no-symbols
python PassRandom.py -l 20 -n 3 --no-uppercase --no-digits
```

| Option | Default | Description |
| --- | --- | --- |
| `-l`, `--length` | `16` | Length of each password |
| `-n`, `--count` | `1` | Number of passwords to print, one per line |
| `--no-uppercase` | off | Exclude uppercase letters (`A-Z`) |
| `--no-digits` | off | Exclude digits (`0-9`) |
| `--no-symbols` | off | Exclude punctuation |
| `--no-ambiguous` | off | Omit `0 O 1 l I`. The GUI checkbox and `exclude_ambiguous=True` offer the same option. |

Lowercase letters cannot be disabled. A length smaller than the number of enabled character groups is rejected; with all groups enabled the minimum is 4 (one character from each group). `--count` must be at least 1. On invalid input the script exits with a non-zero status and a short message.

### GUI

```bash
python PassRandom-Gui.py
```

The window offers a length field (default 16), checkboxes for uppercase letters, symbols and digits (all checked by default), a Generate button and a Copy button. Copy writes the current password to the clipboard; if nothing has been generated yet, it generates one first. Invalid length values are shown in an error dialog. The window title and labels are in Chinese.

### As a module

```python
from password_generator import generate_password

generate_password(16)  # lowercase + uppercase + digits + punctuation
generate_password(24, include_uppercase=False, include_symbols=False, include_digits=False)
```

The signature is `generate_password(length: int = 16, *, include_uppercase: bool = True, include_symbols: bool = True, include_digits: bool = True) -> str`. It raises `ValueError` when `length < 1` or when `length` is smaller than the number of enabled groups.

## Project Structure

```
RandomCharacterGeneration/
├── password_generator.py        # generate_password(): the core generator
├── PassRandom.py                # command-line entry point
├── PassRandom-Gui.py            # Tkinter GUI entry point
├── tests/test_password_generator.py
├── CHANGELOG.md
└── ROADMAP.md
```

## Testing

```bash
python -m unittest discover -s tests -v
```

The tests check password length and presence of the selected groups, the lowercase-only mode, and rejection of a too-short length. CI runs the same command on Python 3.12.

## Documentation

- [CHANGELOG.md](CHANGELOG.md) — release history
- [ROADMAP.md](ROADMAP.md) — planned changes

## License

MIT — see [LICENSE](LICENSE).
