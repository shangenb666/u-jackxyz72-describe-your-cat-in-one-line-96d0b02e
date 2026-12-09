"""Describe Miso in one line.

Craft: a named cat with two visible defects (one eye, half an ear)
so the portrait is checkable at a glance, a 4:12 a.m. ritual instead
of a generic 'wakes me early', a verbatim whispered plea, and an
ending that is an already-happened act — he operates the snooze
button himself — rather than an adjective about being cute.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Miso, a one-eyed orange tabby with half his left ear missing, "
    "holds court on my chest at 4:12 a.m., kneading until I whisper "
    "'five more minutes' — then he headbutts the snooze button himself."
)
CAP = 200


def main() -> int:
    if not ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > CAP:
        print(f"gate violated: {len(ENTRY)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
