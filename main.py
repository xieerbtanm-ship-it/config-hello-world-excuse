#!/usr/bin/env python3
"""Write the make.fun one-line excuse entry to /output/entry.txt."""

import os
import sys

ENTRY = "A 400-line config file for hello world is my way of whispering 'I don't trust the universe' in YAML."
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    if not (1 <= len(text) <= 300):
        raise ValueError(f"entry length {len(text)} is outside 1-300 characters")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Validate, write without a trailing newline, and read back to verify."""
    validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("verification failed: file content does not match entry")
    if written.endswith(("\n", "\r")):
        raise ValueError("verification failed: unexpected trailing newline")
    return written


def main() -> int:
    try:
        written = write_entry(ENTRY)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(written)
    print(f"Character count: {len(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
