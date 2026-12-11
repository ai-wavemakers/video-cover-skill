#!/usr/bin/env python3
"""Read-only geometry and near-duplicate checks for a video cover candidate set."""

from __future__ import annotations

import argparse
import itertools
import sys
from pathlib import Path

from PIL import Image, ImageOps


def dhash(image: Image.Image, crop: tuple[float, float, float, float] | None = None) -> int:
    """Return a 64-bit difference hash for the full image or a fractional crop."""
    if crop:
        w, h = image.size
        box = (int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h))
        image = image.crop(box)
    grey = ImageOps.grayscale(image).resize((9, 8), Image.Resampling.LANCZOS)
    values = list(grey.get_flattened_data())
    bits = 0
    for y in range(8):
        for x in range(8):
            bits = (bits << 1) | int(values[y * 9 + x] > values[y * 9 + x + 1])
    return bits


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=Path, help="Finished PNG covers to inspect")
    parser.add_argument("--expected", type=int, default=None, help="Optional exact candidate count")
    args = parser.parse_args()
    failed = False
    if args.expected is not None and len(args.images) != args.expected:
        print(f"FAIL: expected {args.expected} images, got {len(args.images)}")
        failed = True
    hashes: dict[Path, tuple[int, int]] = {}
    for path in args.images:
        if not path.is_file():
            print(f"FAIL: missing {path}")
            failed = True
            continue
        try:
            with Image.open(path) as image:
                w, h = image.size
                if image.format != "PNG" or w * 4 != h * 3:
                    print(f"FAIL: {path.name} is {image.format} {w}x{h}; require exact 3:4 PNG")
                    failed = True
                else:
                    print(f"OK: {path.name} — {w}x{h}")
                hashes[path] = (dhash(image), dhash(image, (0, 0.32, 1, 1)))
        except Exception as exc:
            print(f"FAIL: cannot read {path}: {exc}")
            failed = True
    for left, right in itertools.combinations(hashes, 2):
        full = (hashes[left][0] ^ hashes[right][0]).bit_count()
        scene = (hashes[left][1] ^ hashes[right][1]).bit_count()
        if full < 8 or scene < 8:
            print(f"REVIEW: possible near-duplicate {left.name} / {right.name} (hash gaps {full}, {scene}); visually compare concepts")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
