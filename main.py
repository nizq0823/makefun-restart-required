"""Honest one-line popup for make.fun: Restart Required to Update.

The popup waits patiently while the user is on a long call, drafting
something unsaved, and deep in a late-night flow state — and then, at the
single worst instant, announces that a restart is required. The line below
is the whole entry: one sentence, no shortcuts, no mercy.

This script checks the line against the entry rules (between 1 and 199
characters, exactly one line, and not just whitespace) and, when it passes,
writes it to /output/entry.txt. Nothing but the Python standard library
is involved.
"""

# The joke lands because the popup picks the worst possible moment — mid-flow, 40 unsaved tabs, and the one brilliant idea that was never written down.

import sys
from pathlib import Path

LINE = "Restart required to install updates — we sat quietly through your 47-minute call, your unsaved novel, and your 2 a.m. flow state, then picked this exact second. Enjoy the spinning wheel."

MAX_CHARS = 199
TARGET = Path("/output/entry.txt")


def _blank(text: str) -> bool:
    return not text.strip()


def _multiline(text: str) -> bool:
    return any(ch in text for ch in ("\n", "\r"))


def _length_ok(text: str) -> bool:
    return 1 <= len(text) <= MAX_CHARS


def check(text: str) -> list[str]:
    """Return a list of problems with the entry line; empty means it passes."""
    problems = []
    if _blank(text):
        problems.append("LINE is blank")
    if _multiline(text):
        problems.append("LINE must be a single line")
    if not _length_ok(text):
        problems.append(
            "LINE must be 1-199 characters, got %d" % len(text)
        )
    return problems


def run() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1

    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")
    print(LINE)
    print("chars: %d" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
