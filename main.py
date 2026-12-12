#!/usr/bin/env python3
"""Entry for the make.fun 3-ingredient home recipe bounty.

Writes one recipe line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

ENTRY = (
    "Sear cabbage wedges cut-side down 5 min, untouched, in a smoking pan; "
    "baste with browned salted butter, finish with lemon — charred, sweet, "
    "steakhouse-rich."
)


def validate_entry(entry):
    """Check the gate rules: 1-160 characters, one line, no double spaces."""
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    return entry


def write_entry():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
