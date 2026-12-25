"""Render game icons and compare their silhouettes at the sizes players see."""
import argparse
import os
from pathlib import Path
import sys

# The Windows offscreen backend can render text as missing-glyph boxes.
if sys.platform != "win32":
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QRect, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QPainter
from PySide6.QtSvg import QSvgRenderer


def save(image, path):
    if not image.save(str(path), "PNG"):
        raise OSError(f"Could not write {path}")


def render(source, size):
    if isinstance(source, QImage):
        return source.scaled(size, size, Qt.KeepAspectRatio, Qt.SmoothTransformation)

    # Supersample the previews while keeping full-size exports bounded.
    scale = min(size * 4, 2048)
    image = QImage(scale, scale, QImage.Format_ARGB32_Premultiplied)
    image.fill(Qt.transparent)
    natural_size = source.viewBoxF().size()
    natural_size.scale(scale, scale, Qt.KeepAspectRatio)
    x = (scale - natural_size.width()) / 2
    y = (scale - natural_size.height()) / 2
    painter = QPainter(image)
    try:
        painter.setRenderHint(QPainter.Antialiasing)
        source.render(painter, QRectF(x, y, natural_size.width(), natural_size.height()))
    finally:
        painter.end()
    return image.scaled(size, size, Qt.IgnoreAspectRatio, Qt.SmoothTransformation)


def check_alpha(image, path):
    last = image.width() - 1
    if any(
        image.pixelColor(x, y).alpha()
        for point in range(last + 1)
        for x, y in ((point, 0), (point, last), (0, point), (last, point))
    ):
        print(f"Check padding: artwork touches the edge of {path.name}", file=sys.stderr)
    if all(
        not image.pixelColor(x, y).alpha()
        for y in range(image.height())
        for x in range(image.width())
    ):
        raise ValueError(f"Rendering is fully transparent: {path.name}")


def compare(inputs, labels, sizes, background, output):
    column = max(max(sizes) + 24, 140)
    sheet_width = 64 + column * len(inputs)
    sheet_height = 38 + sum(size + 24 for size in sizes)
    if sheet_width * sheet_height > 24_000_000:
        raise ValueError("Comparison sheet is too large. Use fewer icons or smaller sizes.")

    sources = []
    for path in inputs:
        if path.suffix.lower() == ".svg":
            graphic = QSvgRenderer(str(path))
            if not graphic.isValid() or graphic.viewBoxF().isEmpty():
                raise ValueError(f"Invalid or empty SVG: {path}")
        elif path.suffix.lower() == ".png":
            graphic = QImage(str(path))
            if graphic.isNull():
                raise ValueError(f"Could not read PNG: {path}")
        else:
            raise ValueError(f"Expected an SVG or PNG: {path}")
        sources.append(graphic)

    exports = [output / "comparison.png"]
    for path, source in zip(inputs, sources):
        if isinstance(source, QSvgRenderer):
            exports.extend(output / f"{path.stem}-{size}.png" for size in sizes)
    if {path.resolve() for path in exports} & {path.resolve() for path in inputs}:
        raise ValueError("An output would overwrite an input. Choose a different output directory.")

    output.mkdir(parents=True, exist_ok=True)
    sheet = QImage(QSize(sheet_width, sheet_height), QImage.Format_ARGB32)
    sheet.fill(QColor("#171a23"))
    painter = QPainter(sheet)
    try:
        painter.setFont(QFont("Sans Serif", 10))
        painter.setPen(QColor("#f1f4ff"))
        for index, title in enumerate(labels):
            x = 64 + index * column
            label = painter.fontMetrics().elidedText(title, Qt.ElideRight, column - 10)
            painter.drawText(QRect(x, 0, column, 36), Qt.AlignCenter, label)

        top = 38
        for size in sizes:
            painter.drawText(QRect(0, top, 64, size + 20), Qt.AlignCenter, f"{size} px")
            for index, (path, source) in enumerate(zip(inputs, sources)):
                x = 64 + index * column
                painter.fillRect(x + 2, top, column - 4, size + 20, background)
                image = render(source, size)
                painter.drawImage(
                    x + (column - image.width()) // 2,
                    top + (size + 20 - image.height()) // 2,
                    image,
                )
                if isinstance(source, QSvgRenderer):
                    target = output / f"{path.stem}-{size}.png"
                    check_alpha(image, target)
                    save(image, target)
            top += size + 24
    finally:
        painter.end()
    save(sheet, output / "comparison.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="SVG drafts or PNG references")
    parser.add_argument("--labels", nargs="+", help="One display label per input, in the same order")
    parser.add_argument("--sizes", nargs="+", type=int, default=[48, 103, 256])
    parser.add_argument("--background", default="#232936", help="Opaque comparison color")
    parser.add_argument("--out-dir", type=Path, default=Path("rendered"))
    args = parser.parse_args()
    if args.labels is not None and len(args.labels) != len(args.inputs):
        parser.error("--labels needs one label for each input")
    labels = args.labels or [path.stem for path in args.inputs]
    sizes = sorted(set(args.sizes))
    color = QColor(args.background)
    if not color.isValid() or color.alpha() != 255:
        parser.error("--background must be an opaque color")
    if sizes[0] < 1 or sizes[-1] > 2048:
        parser.error("sizes must be between 1 and 2048 pixels")
    if len({path.stem.casefold() for path in args.inputs}) != len(args.inputs):
        parser.error("use distinct names for drafts and references")

    app = QGuiApplication([])
    try:
        compare(args.inputs, labels, sizes, color, args.out_dir)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
