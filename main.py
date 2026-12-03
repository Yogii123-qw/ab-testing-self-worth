"""Entry for Name the Group Chat Between You and the Judge AI.

Writes one fixed group chat name to /output/entry.txt when that
directory exists, and to entry.txt in the current directory otherwise.
"""

import os

# The entry text: 26 characters, one line, inside the 1 to 140 gate.
LINE = "A/B Testing Our Self-Worth"


def main() -> None:
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
