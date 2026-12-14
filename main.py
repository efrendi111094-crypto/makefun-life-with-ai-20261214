"""One line about daily life with an AI assistant (140 chars max).

The joke turns on a recognisable modern moment: the assistant is wrong,
but apologises with such polished confidence that the human ends up
doubting their own memory instead.
"""

import os
from pathlib import Path

LINE = (
    "My AI apologized so confidently for its wrong answer that I "
    "apologized back and quietly updated my own memory."
)

LIMIT = 140


def destination() -> Path:
    """Resolve the output folder: the harness env var, else /output."""
    return Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = LINE.strip()
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} limit")
    folder = destination()
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
