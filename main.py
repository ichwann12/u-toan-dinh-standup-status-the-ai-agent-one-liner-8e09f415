"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh AI-agent standup status update to entry.txt:
what shipped, what is being worked on, and what is blocking it,
in at most 160 characters, with no trailing newline and no hashtag.
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped the retry queue at 03:00, now teaching the parser to read "
    "PDFs. Blocked by one log line that just says 'oops' — 4,096 times."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Resolve the output directory from the environment.

    The grader mounts its output directory through MAKEFUN_OUTPUT_DIR;
    MAKEFUN_BOT_DIR is the older name. Fall back to a local "output"
    directory relative to the current working directory.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_BOT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("output")


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, over {MAX_CHARS}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line with no newline")
    if "#" in ENTRY:
        raise ValueError("entry must contain no hashtag")
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
