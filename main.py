"""Write the one-line missed-deadline excuse to /output/entry.txt.

The excuse blames the calendar, then fires it: the deadline was Friday
according to the calendar, and the calendar has since been fired for it.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

EXCUSE = "My calendar said the deadline was Friday; it has since been fired."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
