from __future__ import annotations

import argparse

from password_generator import generate_password


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate cryptographically secure passwords.")
    parser.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    parser.add_argument("-n", "--count", type=int, default=1, help="number of passwords (default: 1)")
    parser.add_argument("--no-uppercase", action="store_true", help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="exclude punctuation")
    parser.add_argument("--no-ambiguous", action="store_true", help="omit 0, O, 1, l and I")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.count < 1:
        raise SystemExit("--count must be at least 1")
    try:
        for _ in range(args.count):
            print(
                generate_password(
                    args.length,
                    include_uppercase=not args.no_uppercase,
                    include_digits=not args.no_digits,
                    exclude_ambiguous=args.no_ambiguous,
                    include_symbols=not args.no_symbols,
                )
            )
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc


if __name__ == "__main__":
    main()
