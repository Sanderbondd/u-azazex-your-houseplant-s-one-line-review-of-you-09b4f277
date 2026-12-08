"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review a houseplant would give its
caretaker to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network.

Use --print to print the entry to stdout instead of writing a file,
handy for a quick inspection with no filesystem side effects.
"""

import argparse
import os
import sys

ENTRY = (
    "Annual review of my human: waters on vibes, sunlight is a rumor, "
    "and I've survived three near-death experiences this quarter \u2014 "
    "promoting myself to senior plant."
)

MIN_CHARS = 1
MAX_CHARS = 199


def gate_check(text):
    """Built-in gate check: 1-199 chars, non-blank, single line."""
    errors = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        errors.append(
            f"length {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        errors.append("entry is blank")
    if "\n" in text.strip():
        errors.append("entry must be a single line")
    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Write a houseplant's one-line review of its human."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        dest="print_only",
        help="print the entry to stdout instead of writing entry.txt",
    )
    args = parser.parse_args()

    errors = gate_check(ENTRY)
    if errors:
        for err in errors:
            print(f"gate check failed: {err}", file=sys.stderr)
        return 1

    if args.print_only:
        print(ENTRY)
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
