#!/usr/bin/env python3
"""Write one funny line: a cat's excuse for knocking it over.

The cat is not sorry. In cat logic, the glass committed the offence
first by occupying prime sunbeam real estate, the floor was merely
the relocation department, and the breakage is a billable service.
That gives the line a concrete scene (a glass, a 3 p.m. sunbeam),
an unrepentant voice, and a twist at the end: payment in tuna.
"""

import os
from pathlib import Path


ENTRY = (
    "Your glass was hogging my 3 p.m. sunbeam, so I relocated it "
    "to the floor \u2014 the shattered bits are just my invoice, "
    "payable in tuna."
)


def output_dir() -> Path:
    """Pick the output directory without deleting anything.

    Preference order: $MAKEFUN_OUTPUT_DIR, then /output when it
    exists (the grader sandbox), then ./output for local runs.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    sandbox_dir = Path("/output")
    if sandbox_dir.is_dir():
        return sandbox_dir
    return Path("./output")


def main() -> None:
    # Gate check: one line, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip() and ENTRY
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
