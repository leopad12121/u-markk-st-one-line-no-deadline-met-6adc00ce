"""Write the one-line missed-deadline excuse to /output/entry.txt.

The excuse blames the calendar, then fires it: the deadline was Friday
according to the calendar, and the calendar has since been fired for it.
Deterministic: the same single line on every run.

Before writing, the program validates its own output against the
competition gate (UTF-8, 1-200 chars, a single line, no trailing newline,
not only whitespace) and exits non-zero instead of writing an entry that
would fail the gate. After writing, it reads the file back and confirms
the bytes on disk are exactly the validated text.
"""

import os
import sys
from pathlib import Path
from typing import Optional

EXCUSE = "My calendar said the deadline was Friday; it has since been fired."

MAX_CHARS = 200


def validate(text: str) -> Optional[str]:
    """Return an error message if text violates the competition gate, else None."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    return None


def main() -> int:
    error = validate(EXCUSE)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(EXCUSE, encoding="utf-8")
    # Read back and confirm the bytes on disk are exactly the validated
    # text, so no encoding or newline translation can slip through.
    if entry_path.read_bytes() != EXCUSE.encode("utf-8"):
        print("gate check failed: written entry differs from validated text",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
