#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard -- v3 entry program.

Writes one museum-placard line (157 characters, inside the 180 limit)
for the office hole punch, treated as a confessional device, to
/output/entry.txt.

Deterministic, standard library only: the line is fixed, so every run
produces the same bytes.

The joke is the register clash: the placard treats a cheap hole punch
with the solemn reverence of a confessional -- paper goes in as sin and
comes out absolved, stamped with two perfect holes, the absolution made
visible and countable -- and then the dry little detail that the
punched-out dots were buried in the tray below, as if the machine kept
the evidence. HR donating it is the last quiet touch: the department
that handles confessions already.
"""

import os

ENTRY = (
    "Confession device, c. 1987. Cast steel. "
    "Sinners fed it paper and it absolved them with two perfect holes; "
    "the dots were buried in the tray below. Gift of HR."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
