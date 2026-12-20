"""A birthday excuse, delivered as a one-line text entry."""

import os

MAX_CHARS = 200
LINE = "I didn't forget your birthday - I remembered it so hard yesterday that my brain filed it under 'already celebrated'."


def validate(candidate):
    """Reject anything that is not exactly one short line.

    Also refuses empty text, so a blank excuse never gets filed away
    as 'already celebrated' by mistake.
    """
    if not candidate.strip():
        raise SystemExit("excuse must not be empty")
    if candidate.count("\n") != 0:
        raise SystemExit("expected a single line, found a newline")
    if len(candidate) > MAX_CHARS:
        raise SystemExit(f"too long: {len(candidate)} > {MAX_CHARS}")


def emit():
    validate(LINE)
    target_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    emit()
