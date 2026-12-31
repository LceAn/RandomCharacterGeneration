from __future__ import annotations

import argparse

from pathlib import Path

from password_generator import generate_password, load_words, phrase_factory


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate cryptographically secure passwords.")
    parser.add_argument("-l", "--length", type=int, help="password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="number of passwords (default: 1)")
    parser.add_argument("--no-uppercase", action="store_true", help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="exclude punctuation")
    parser.add_argument("--no-ambiguous", action="store_true", help="omit 0, O, 1, l and I")
    parser.add_argument("--exclude", default="", help="also omit these individual characters")
    parser.add_argument("--wordlist", type=Path, help="switch to passphrases using local UTF-8 words")
    parser.add_argument("--words", type=int, help="words per phrase (default: 8)")
    parser.add_argument("--separator", help="single character between words (default: -)")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if args.count < 1:
        parser.error("--count must be at least 1")
    try:
        if args.wordlist is not None:
            if any((args.length is not None, args.no_uppercase, args.no_digits, args.no_symbols,
                    args.no_ambiguous, args.exclude)):
                parser.error("character options cannot be combined with --wordlist")
            draw = phrase_factory(load_words(args.wordlist),
                                  8 if args.words is None else args.words,
                                  "-" if args.separator is None else args.separator)
            for _ in range(args.count):
                print(draw())
            return
        if args.words is not None or args.separator is not None:
            parser.error("--words and --separator require --wordlist")
        for _ in range(args.count):
            print(generate_password(
                16 if args.length is None else args.length,
                include_uppercase=not args.no_uppercase,
                include_digits=not args.no_digits,
                exclude_ambiguous=args.no_ambiguous,
                include_symbols=not args.no_symbols,
                exclude=args.exclude,
            ))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
