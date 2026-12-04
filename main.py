"""Bitcoin Prediction Price Tomorrow — v2 entry.

Writes the forecast text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). The forecast targets the Dec 6 close (the close of
the day after entries close on Dec 5), per the competition brief.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Dec 6 close: $50,250. The $52,000 floor broke Dec 4 with a $50,100 low "
    "\u2014 a second lower low after the post-quantum flush wiped $1.8B of "
    "leverage. Broken support is resistance: rallies into $52,000 get sold; "
    "the $50,100 shelf is the magnet. A close above $52,850 disproves it."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    ENTRY.encode("utf-8")  # must be valid UTF-8

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)
    assert stat.S_IMODE(target.stat().st_mode) == 0o644

    written = target.read_text(encoding="utf-8")
    assert written == ENTRY, "written entry does not match the forecast text"
    assert 1 <= len(written) <= 280, "written entry breaches the 1-280 gate"


if __name__ == "__main__":
    main()
