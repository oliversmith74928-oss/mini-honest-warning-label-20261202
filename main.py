"""The Most Honest Warning Label for Humans — entry program.

Writes a single one-line warning label (at most 25 words, 1-180
characters) to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic:
the same label is written on every run. Only the Python standard
library is used, and the program writes only into the output
directory given by the MAKEFUN_OUTPUT_DIR environment variable
(falling back to /output).

The label is a warning in the classic printed-label voice: it opens
with WARNING, names a truth almost everyone recognises in
themselves, and lands the punch with repetition — no formatting,
no notes, one plain line.
"""

import os

LABEL = "WARNING: This human did not read the instructions, will not read the instructions, and will blame the instructions."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
