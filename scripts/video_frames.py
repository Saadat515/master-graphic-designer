#!/usr/bin/env python3
"""Extract frames, a labeled contact sheet and palettes from a video.

Usage: video_frames.py <video> [frame_count] [output_dir]
Requires ffmpeg and Pillow. Sampling always covers the hook (0s, 0.5s,
1s) plus evenly spaced frames, so the opening is never missed. Shot
counts from sampled frames are estimates, labeled as such. The whole
-video palette aggregates per-frame palettes weighted by frame share.
"""
import json
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw


def probe(path: str) -> dict:
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_streams", "-show_format", path],
            capture_output=True, text=True, check=True).stdout
    except FileNotFoundError:
        print("error: ffprobe not found; install ffmpeg")
        raise SystemExit(2)
    except subprocess.CalledProcessError:
        print(f"error: cannot probe video: {path}")
        raise SystemExit(2)
    data = json.loads(out)
    stream = next(s for s in data["streams"] if s["codec_type"] == "video")
    fps = stream.get("avg_frame_rate", "0/1")
    num, _, den = fps.partition("/")
    return {"duration": float(data["format"]["duration"]),
            "width": stream["width"], "height": stream["height"],
            "fps": float(num) / float(den or 1)}


def palette(img: Image.Image, count: int = 4):
    small = img.convert("RGB").resize((200, max(1, int(200 * img.height / img.width))))
    q = small.quantize(colors=count, method=Image.MEDIANCUT)
    pal = q.getpalette()
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [(f"#{pal[i*3]:02X}{pal[i*3+1]:02X}{pal[i*3+2]:02X}", 100 * n / total)
            for n, i in counts]


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2
    video = sys.argv[1]
    if not Path(video).exists():
        print(f"error: video not found: {video}")
        return 2
    try:
        count = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    except ValueError:
        print("error: frame_count must be a number")
        return 2
    out_dir = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(tempfile.mkdtemp(prefix="video_frames_"))
    out_dir.mkdir(parents=True, exist_ok=True)

    info = probe(video)
    print(f"duration {info['duration']:.1f}s  {info['width']}x{info['height']}  {info['fps']:.2f} fps")
    dur = info["duration"]
    times = sorted({round(min(t, max(0.0, dur - 0.05)), 2) for t in [0.0, 0.5, 1.0] if t < dur}
                   | {round(dur * (i + 0.5) / count, 2) for i in range(count)})

    frames, aggregate = [], Counter()
    for i, t in enumerate(times):
        frame_path = out_dir / f"frame_{i:02d}_{t:.1f}s.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-ss", f"{t:.2f}",
                        "-i", video, "-frames:v", "1", str(frame_path)], check=True)
        img = Image.open(frame_path)
        frames.append((t, img))
        pal = palette(img)
        for hexv, share in pal:
            aggregate[hexv] += share / len(times)
        print(f"frame {i} at {t:.1f}s  palette: {', '.join(f'{h} {s:.0f}%' for h, s in pal)}")

    print("whole-video palette (frame-weighted): " +
          ", ".join(f"{h} {s:.0f}%" for h, s in aggregate.most_common(6)))
    print(f"sampled {len(times)} frames; any shot count from these is an estimate, not a measurement")

    thumb_w, label_h = 270, 22
    thumbs = []
    for t, f in frames:
        thumb = f.resize((thumb_w, int(thumb_w * f.height / f.width)))
        labeled = Image.new("RGB", (thumb_w, thumb.height + label_h), (20, 20, 20))
        labeled.paste(thumb, (0, label_h))
        ImageDraw.Draw(labeled).text((6, 4), f"{t:.1f}s", fill=(255, 255, 255))
        thumbs.append(labeled)
    sheet = Image.new("RGB", (thumb_w * len(thumbs), thumbs[0].height))
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, (i * thumb_w, 0))
    sheet_path = out_dir / "contact_sheet.jpg"
    sheet.save(sheet_path, quality=88)
    print(f"contact sheet: {sheet_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
