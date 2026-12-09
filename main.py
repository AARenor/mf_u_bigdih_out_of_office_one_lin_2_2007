"""Write the one-line out-of-office entry for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "Out till Monday. I took the good scissors. Sorry."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
