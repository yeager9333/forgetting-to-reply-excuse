#!/usr/bin/env python3
"""Write one excuse for a forgotten reply to the output folder."""

import os
import stat
from pathlib import Path

EXCUSE = (
    "Sorry, I read your text with raw-chicken hands, assigned the reply "
    "to Future Me, and Future Me has been ghosting both of us ever since."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        output_dir.chmod(0o755)
    except OSError:
        pass
    target = output_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
