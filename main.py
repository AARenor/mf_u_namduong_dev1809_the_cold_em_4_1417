"""Write one cold-email subject-line formula for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Formula: {Name}, {one fact}? Example: Dana, your contact form 404s on Safari."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
