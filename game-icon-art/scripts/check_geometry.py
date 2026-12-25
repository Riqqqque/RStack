"""Compare an exported PNG with an approved transparent reference."""
import argparse
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage


def load(path):
    image = QImage(str(path), "PNG")
    if image.isNull():
        raise ValueError(f"Cannot read PNG: {path}")
    return image.convertToFormat(QImage.Format_RGBA8888)


def check(reference, draft, regions):
    width, height = reference.width(), reference.height()
    for x, y, w, h in regions:
        if min(x, y) < 0 or min(w, h) < 1 or x + w > width or y + h > height:
            raise ValueError(f"Invalid reference rectangle: {x} {y} {w} {h}")

    if reference.size() != draft.size():
        raise ValueError("Canvas dimensions differ. Use --resize-reference for smaller exports.")

    original = bytes(reference.constBits())
    revised = bytes(draft.constBits())
    alpha = original[3::4]
    if not any(alpha) or min(alpha) == 255:
        raise ValueError("Reference needs both visible artwork and transparency.")
    differences = sum(a != b for a, b in zip(alpha, revised[3::4]))
    print(f"{width} x {height} | changed alpha pixels: {differences}")
    for x, y, w, h in regions:
        changed = 0
        for row in range(y, y + h):
            start = 4 * (row * width + x)
            for offset in range(start, start + 4 * w, 4):
                if original[offset:offset + 4] != revised[offset:offset + 4]:
                    changed += 1
        print(f"Protected region {x},{y} {w} x {h} | changed RGBA pixels: {changed}")
        differences += changed
    return differences == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--protect", nargs=4, action="append", type=int,
                        metavar=("X", "Y", "WIDTH", "HEIGHT"), default=[])
    parser.add_argument("--resize-reference", action="store_true",
                        help="Downscale the reference to the exported size before comparison")
    args = parser.parse_args()
    try:
        reference = load(args.reference)
        draft = load(args.draft)
        if args.resize_reference and reference.size() != draft.size():
            if (draft.width() > reference.width() or
                    draft.width() * reference.height() != draft.height() * reference.width()):
                parser.error("Only proportional downscaling is supported.")
            reference = reference.scaled(draft.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            reference = reference.convertToFormat(QImage.Format_RGBA8888)
        return 0 if check(reference, draft, args.protect) else 1
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
