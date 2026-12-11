#!/usr/bin/env python3
"""Write the one-line session-expired notice to /output/entry.txt.

Deterministic and self-contained: no network, no input, no randomness.
The entry is validated against the competition gate before anything is
written, and the written bytes are read back and verified afterwards.
"""

import os
import sys

ENTRY = (
    "Your session expired while you read our terms; apparently, "
    "reading them was the suspicious activity."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate(entry):
    """Raise ValueError unless entry passes every gate rule."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    # Reject every line-break flavour, not just \n and \r: the Unicode
    # line/paragraph separators would also split the entry visually.
    for separator in ("\n", "\r", "\u2028", "\u2029"):
        if separator in entry:
            raise ValueError(
                "entry must be exactly one line (found U+%04X)"
                % ord(separator)
            )
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for char in entry:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry contains a control character")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)

    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("read-back verification failed: bytes differ")
    if written.decode("utf-8") != ENTRY:
        raise RuntimeError("read-back verification failed: text differs")

    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
