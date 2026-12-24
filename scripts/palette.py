#!/usr/bin/env python3
"""Extract a measured color palette from an image.

Usage: palette.py <image> [colors]
Prints hex values with share, role and contrast, plus dimensions and
perceptual brightness/saturation. Measurement with stated limits:
downscaling and quantization average small details, so a thin accent
can shrink or shift; saturated low-share colors are reported separately
as accent candidates. Treat shares as approximate (+/- a few percent),
not exact.
"""
import colorsys
import sys

from PIL import Image, ImageOps


def luminance(r, g, b):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast(a, b):
    la, lb = luminance(*a), luminance(*b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2
    path = sys.argv[1]
    try:
        count = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    except ValueError:
        print("error: colors must be a number")
        return 2
    try:
        img = Image.open(path)
    except FileNotFoundError:
        print(f"error: image not found: {path}")
        return 2
    except Exception as e:
        print(f"error: cannot open image: {e}")
        return 2

    img = ImageOps.exif_transpose(img)  # honor EXIF orientation
    notes = []
    if img.info.get("icc_profile"):
        notes.append("ICC profile present; values read as sRGB, wide-gamut colors may shift")
    if img.mode in ("RGBA", "LA", "P"):
        alpha = img.convert("RGBA").getchannel("A")
        transparent = sum(1 for a in alpha.getdata() if a < 250) / (img.width * img.height)
        if transparent > 0.01:
            notes.append(f"{transparent:.0%} transparent pixels composited on white")
        bg = Image.new("RGB", img.size, (255, 255, 255))
        bg.paste(img.convert("RGBA"), mask=alpha)
        img = bg
    else:
        img = img.convert("RGB")
    width, height = img.size
    scale = min(1.0, 400 / width)
    small = img.resize((max(1, int(width * scale)), max(1, int(height * scale))))
    quantized = small.quantize(colors=count, method=Image.MEDIANCUT)
    palette = quantized.getpalette()
    counts = sorted(quantized.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    entries = []
    for n, idx in counts:
        rgb = tuple(palette[idx * 3: idx * 3 + 3])
        entries.append((rgb, 100 * n / total))

    print(f"file: {path}")
    print(f"dimensions: {width}x{height}  aspect: {width / height:.3f}")
    for note in notes:
        print(f"note: {note}")
    print("palette (share approximate):")
    bg_rgb = entries[0][0]
    for i, (rgb, share) in enumerate(entries):
        role = "background/dominant" if i == 0 else ("support" if share >= 8 else "accent/detail")
        print(f"  #{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}  {share:5.1f}%  {role}"
              f"  contrast vs dominant {contrast(rgb, bg_rgb):.1f}:1")

    # Accent rescue: saturated colors quantization may have swallowed.
    buckets = {}
    for r, g, b in small.getdata():
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s > 0.55 and v > 0.35:
            key = (round(h * 12), r // 32, g // 32, b // 32)
            buckets.setdefault(key, []).append((r, g, b))
    accents = []
    for px in buckets.values():
        share = 100 * len(px) / (small.width * small.height)
        if 0.2 <= share < 8:
            avg = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
            if all(contrast(avg, e[0]) > 1.6 or abs(share - e[1]) > 3 for e in entries):
                accents.append((avg, share))
    for rgb, share in sorted(accents, key=lambda x: -x[1])[:3]:
        print(f"  accent candidate #{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}  ~{share:.1f}% (saturated, low share)")

    pixels = list(small.getdata())
    brightness = sum(luminance(*p) for p in pixels) / len(pixels)
    saturation = sum(colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)[1] for r, g, b in pixels) / len(pixels)
    print(f"perceptual brightness (relative luminance): {brightness:.2f}  average saturation (HSV): {saturation:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
