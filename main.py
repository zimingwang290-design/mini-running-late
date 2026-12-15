#!/usr/bin/env python3
"""Entry generator: funniest reason you are running late.

Late excuses work best when they are oddly specific and
treated with total seriousness.  Here a swan has annexed
the driveway and declared it a sovereign republic, and the
speaker reports the diplomatic cost -- three bags of
breadcrumbs -- like a negotiator filing a report.  The
deadpan geopolitics is what makes it land.

The contest caps entries at 200 characters; this one is
122.  Validation runs before writing so a careless edit
cannot produce an invalid artifact, and the output path
defaults to /output with a MAKEFUN_OUTPUT_DIR override.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 200

ENTRY_STRING = (
    "A swan annexed my driveway this morning and declared it "
    "a sovereign republic; negotiations took three bags of "
    "breadcrumbs."
)


def validate(entry: str) -> None:
    """Length, blankness, and one-line checks."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
