#!/usr/bin/env python3
"""Extract a measured color palette from an image.

Usage: palette.py <image> [colors]
Prints hex values with their share of the image, plus dimensions and
average brightness and saturation. Measurement, not guessing.
"""
import colorsys
import sys

from PIL import Image


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: palette.py <image> [colors]")
        return 2
    path = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 6

    img = Image.open(path).convert("RGB")
    width, height = img.size
    small = img.resize((160, max(1, int(160 * height / width))))
    quantized = small.quantize(colors=count, method=Image.MEDIANCUT)
    palette = quantized.getpalette()
    counts = sorted(quantized.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)

    print(f"file: {path}")
    print(f"dimensions: {width}x{height}  aspect: {width / height:.3f}")
    print("palette:")
    for n, idx in counts:
        r, g, b = palette[idx * 3 : idx * 3 + 3]
        print(f"  #{r:02X}{g:02X}{b:02X}  {100 * n / total:5.1f}%")

    pixels = list(small.getdata())
    brightness = sum(sum(p) / 3 for p in pixels) / len(pixels) / 255
    saturation = sum(colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[1] for r, g, b in pixels) / len(pixels)
    print(f"average brightness: {brightness:.2f}  average saturation: {saturation:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
