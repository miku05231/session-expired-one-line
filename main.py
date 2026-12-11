"""Entry for make.fun's "Your Session Has Expired: The One-Line Version That Hurts".

Writes one expired-session notice line to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Session expired due to inactivity. Please log in again to retype the 2,000 "
    "words you were inactively typing."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
