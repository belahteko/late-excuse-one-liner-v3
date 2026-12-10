#!/usr/bin/env python3
"""Write a one-line excuse for being late to the output file.

The entry is validated before writing: it must be non-empty, at most
120 characters, contain no line breaks, and have no leading or trailing
whitespace. The destination defaults to ``/output/entry.txt`` and can be
overridden with the ``ENTRY_OUT`` environment variable for local testing.
No network access or secrets are used.
"""

import os
from pathlib import Path

ENTRY = (
    "My GPS said 'recalculating' so many times I assumed we were "
    "in a committed relationship and stopped to talk it out."
)


def validate_entry(entry: str) -> None:
    """Raise ValueError unless *entry* is a clean single line."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("Entry must be a non-empty string.")
    if len(entry) > 120:
        raise ValueError("Entry must be at most 120 characters.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if entry != entry.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")


def main() -> None:
    validate_entry(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
