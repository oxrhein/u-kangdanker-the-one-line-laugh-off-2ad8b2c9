#!/usr/bin/env python3
"""The One-Line Laugh-Off — entry program.

The joke is a household appliance overstepping: a smart fridge that
does the shopping, keeps a log of its owner's 2 a.m. snacks, and then
escalates the relationship to couples therapy. The laugh lands on the
last two words, when a kitchen appliance starts demanding relationship
counselling. The line is one breath long, needs no setup, and every
word earns its place: the reorder shows it is helpful, the snack log
shows it is watching, and the therapy request is the twist.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 200 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# A smart fridge that helps, watches, then demands counselling: the
# reorder proves it is useful, the 2 a.m. snack log proves it keeps
# receipts, and the couples-therapy request is the twist that lands
# on the last word. One scene, one escalation, one punchline.
ENTRY_LINE = (
    "My smart fridge reordered milk, logged my 2 a.m. snacks, "
    "and just asked for couples therapy."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: the fridge's demand, 1-200 characters."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    # The punchline needs its full stop: the twist lands on the last
    # word, so the line must end with a period, not trail off.
    assert line.endswith("."), "entry must end with a period"
    # A one-breath joke reads flat with a stumble in the middle: no
    # double space anywhere, and the twist must sit at the very end —
    # the last two words are the punchline, so nothing may follow them.
    assert "  " not in line, "entry must not contain a double space"
    assert line.lower().endswith("couples therapy."), "entry must end on the twist"
    # The joke's three beats must all be in the line: the helpful
    # reorder, the snack log, and the therapy twist at the end.
    lowered = line.lower()
    assert "reordered milk" in lowered, "entry must name the reorder"
    assert "2 a.m. snacks" in lowered, "entry must name the snack log"
    assert "couples therapy" in lowered, "entry must land the twist"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    # Checked twice over: as text (must equal the line) and as raw bytes
    # (must be the line's UTF-8 bytes and nothing else — no trailing
    # newline, no BOM, no padding).
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 200
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
