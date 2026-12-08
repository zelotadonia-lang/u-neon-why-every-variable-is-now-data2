#!/usr/bin/env python3
"""Why every variable is now data2: the one-liner.

The program writes a single line to /output/entry.txt: an AI agent's
flat, confident explanation for renaming every variable in a codebase
to data2.
"""

import os

LINE = "Every variable is data2 now. grep found 47 bugs in one place, which I fixed by changing data2 to data2."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the output as another user, so the file must be
    # readable by everyone, not just the user that ran the program.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
