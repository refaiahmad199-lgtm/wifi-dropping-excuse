#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry."""

import os
from pathlib import Path

TEXT = (
    "I didn't drop at 9:47 p.m.; with 37 devices, three Zoom calls, and the "
    "neighbour's microwave screaming, I faked death just to hear you say "
    "'please' to a blinking box."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(TEXT + "\n", encoding="utf-8")
    output_file.chmod(0o644)
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
