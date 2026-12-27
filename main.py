"""The Semicolon Survived Alone."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Dan — I typed 'sounds good' at 9:04, then spent three "
    "days adding punctuation so it wouldn't sound desperate; this "
    "semicolon is the survivor."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 160 characters, line end counted.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 159, len(ENTRY)
    assert "Dan" in ENTRY and "9:04" in ENTRY and "three days" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    assert "http" not in ENTRY and "@" not in ENTRY
    # Excuse shape: the tiny draft first, the desperate editing second,
    # and the surviving semicolon saved for the final clause.
    assert ENTRY.startswith("Sorry, Dan")
    assert ENTRY.endswith("semicolon is the survivor.")
    assert ENTRY.index("sounds good") < ENTRY.index("desperate")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # Exactly one semicolon survives in the text itself, matching
    # the punchline; a second one would spoil the survivor gag.
    assert ENTRY.count(";") == 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
