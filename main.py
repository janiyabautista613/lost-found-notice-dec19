#!/usr/bin/env python3
"""Write one lost-and-found notice nobody wants to claim.

The notice stays polite and official while its details escalate:
an earring, a loosened tie, and finally a name badge that makes
claiming any one item mean claiming the whole story.
"""

import os
from pathlib import Path

NOTICE = (
    "FOUND by the photocopier after Friday's staff party: one earring, "
    "a loosened tie, and a name badge: 'Head of HR.' "
    "Please claim all three together at Reception."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTICE, encoding="utf-8")


if __name__ == "__main__":
    main()
