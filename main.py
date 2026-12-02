#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — a make.fun entry.

Writes the one line a navigation device says out loud at the moment
it finally gives up on its driver, to /output/entry.txt.
"""

import os

LINE = "I won't reroute you. You would only ignore it again."
# Written with no trailing newline: the file must hold exactly this
# 52-character line, inside the competition's 1-200 character gate.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
