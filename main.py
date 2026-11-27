"""One Word From Your Ex — entry program.

Writes exactly one word, the word my ex would use to describe me,
to /output/entry.txt: "backup" — kept on the shelf, never the first choice.

The word was chosen in the build session: a single real word an ex would
say ("he was the backup"), funny on first reading, painfully true, and
impossible to swap for a near synonym ("spare", "reserve", "second-string"
all lose the edge).
"""

import os
import stat

WORD = "backup"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
