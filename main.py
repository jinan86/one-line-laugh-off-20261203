#!/usr/bin/env python3
"""The One-Line Laugh-Off -- entry program.

Writes a single original one-line joke to /output/entry.txt.
Python 3 standard library only. Deterministic, no network access.
"""

import os

JOKE = (
    "My GPS has said 'recalculating' so many times it's basically "
    "narrating my life choices now."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_entry(text: str) -> str:
    """Check the entry against the gate: 1-200 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Validate the joke and write it to path. Returns the validated text."""
    entry = validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(entry)
    except OSError as exc:
        raise RuntimeError("could not write entry to %s: %s" % (path, exc)) from exc
    return entry


def main() -> None:
    write_entry(JOKE)


if __name__ == "__main__":
    main()
