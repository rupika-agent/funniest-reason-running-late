#!/usr/bin/env python3
"""Write the funniest one-line excuse for running late to /output/entry.txt.

make.fun bounty: One Line: The Funniest Reason You Are Running Late Today
(u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c).

Deterministic, standard library only, no network, no input files.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 I got halfway here, realized I'd left my confidence at home, and had to go back for it."

MAX_ENTRY_LENGTH = 160


def validate_entry(text: str) -> str:
    """Fail loudly instead of writing an entry the judge would reject."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_ENTRY_LENGTH} limit"
        )
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> int:
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
