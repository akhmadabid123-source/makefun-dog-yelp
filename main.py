"""A Dog's One-Line Yelp Review entry.

Dog logic: the alarm clock is not an enemy, it is staff. It drags the
human out of bed at six, and breakfast follows one minute later. Five
stars, punch word last: 6:01.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars for the alarm clock: it drags him out of bed at six, "
    "and I'm fed by 6:01."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(REVIEW, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
