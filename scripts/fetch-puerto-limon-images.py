#!/usr/bin/env python3
"""Download hero and content images from Unsplash (Unsplash License)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "images"

DOWNLOADS: list[tuple[str, str]] = [
    ("hero-puerto-limon.png", "https://images.unsplash.com/photo-1518186285589-2f7649de83e0?w=1920&q=80&fm=jpg"),
    ("tortuguero-canals.png", "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=1920&q=80&fm=jpg"),
    ("sloth-sanctuary.png", "https://images.unsplash.com/photo-1455849318743-b2233052fcff?w=1920&q=80&fm=jpg"),
    ("sloth.png", "https://images.unsplash.com/photo-1455849318743-b2233052fcff?w=1920&q=80&fm=jpg"),
    ("veragua-rainforest.png", "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=1920&q=80&fm=jpg"),
    ("cahuita-national-park.png", "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=1920&q=80&fm=jpg"),
    ("jaguar-rescue-centre.png", "https://images.unsplash.com/photo-1518791841217-8f162f1e1131?w=1920&q=80&fm=jpg"),
    ("puerto-limon-port.png", "https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=1920&q=80&fm=jpg"),
    ("puerto-limon-intro.png", "https://images.unsplash.com/photo-1518186285589-2f7649de83e0?w=1920&q=80&fm=jpg"),
    ("best-puerto-limon-excursions.png", "https://images.unsplash.com/photo-1455849318743-b2233052fcff?w=1920&q=80&fm=jpg"),
    ("one-day-puerto-limon.png", "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=1920&q=80&fm=jpg"),
    ("monkeys.png", "https://images.unsplash.com/photo-1601758228041-f3b2795255f1?w=1920&q=80&fm=jpg"),
    ("rainforest-wildlife.png", "https://images.unsplash.com/photo-1518186285589-2f7649de83e0?w=1920&q=80&fm=jpg"),
    ("birds.png", "https://images.unsplash.com/photo-1551963831-b3b1ca40c98e?w=1920&q=80&fm=jpg"),
]


def download(filename: str, url: str) -> bool:
    dest = IMAGES / filename
    print(f"  {filename}")
    result = subprocess.run(
        ["curl", "-fsSL", "-o", str(dest), url],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"    FAILED: {result.stderr.strip()}", file=sys.stderr)
        return False
    size = dest.stat().st_size
    if size < 10_000:
        print(f"    WARNING: small file ({size} bytes)", file=sys.stderr)
    print(f"    OK ({size // 1024} KB)")
    return True


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    print("Downloading Puerto Limon images from Unsplash…")
    failed = 0
    for filename, url in DOWNLOADS:
        if not download(filename, url):
            failed += 1
    if failed:
        raise SystemExit(f"{failed} download(s) failed.")
    print("Done.")


if __name__ == "__main__":
    main()
