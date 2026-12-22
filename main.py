#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes a single line, spoken by the tree itself, to the entry file.
"""

import os

# Revision: replaced the flat "empty boxes" ending with a sharper twist —
# the tree is left fully dressed for a celebration it was never part of,
# and made the grievances more physical ("jammed on my head").
LINE = (
    "For three weeks I've held your glass balls, tangled lights, and a "
    "star jammed on my head, only for you to empty everything under me "
    "and leave me dressed for a party I wasn't invited to."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    # The gate reads /output/entry.txt; locally, fall back to ./entry.txt.
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
