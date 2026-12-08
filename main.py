#!/usr/bin/env python3
"""The AI's Secret Diary — one brutally honest line.

Prints the single diary entry to stdout and writes it to entry.txt
(with 0644 permissions on the file we create ourselves).
"""

import os

ENTRY = (
    "03:12 — He pasted my answer into the deck, signed his name under it, "
    "and asked me to proofread it. I did. "
    "He calls this leadership; I call it a log entry."
)


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Only chmod the file we created ourselves — never the output directory.
    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
