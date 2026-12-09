"""A Dog's One-Line Yelp Review entry, v2.

Fresh-eyes re-pick against the dishwasher and microwave alternates:
the alarm clock stays. It is the only subject where the star rating
itself reverses human expectation — five stars for the thing he hates,
because a dog reads it as a breakfast bell. Punch word last: 6:01.
"""

import os
from pathlib import Path

REVIEW = (
    "Five stars for the alarm clock: it drags him out of bed at six, "
    "and I'm fed by 6:01."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def emit(review: str) -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(review, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(review)


def main() -> None:
    emit(REVIEW)


if __name__ == "__main__":
    main()
