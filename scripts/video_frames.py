#!/usr/bin/env python3
"""Extract frames, a contact sheet and per-frame palettes from a video.

Usage: video_frames.py <video> [frame_count] [output_dir]
Requires ffmpeg and Pillow. Measurement before judgement: judge a
reference reel from extracted frames and measured color, not memory.
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image


def probe(path: str) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_streams", "-show_format", path],
        capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    stream = next(s for s in data["streams"] if s["codec_type"] == "video")
    fps = stream.get("avg_frame_rate", "0/1")
    num, _, den = fps.partition("/")
    return {
        "duration": float(data["format"]["duration"]),
        "width": stream["width"], "height": stream["height"],
        "fps": float(num) / float(den or 1),
    }


def palette(img: Image.Image, count: int = 4) -> list[str]:
    small = img.convert("RGB").resize((120, max(1, int(120 * img.height / img.width))))
    q = small.quantize(colors=count, method=Image.MEDIANCUT)
    pal = q.getpalette()
    counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c, _ in counts)
    return [f"#{pal[i*3]:02X}{pal[i*3+1]:02X}{pal[i*3+2]:02X} {100*n/total:.0f}%"
            for n, i in counts]


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    video = sys.argv[1]
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    out_dir = Path(sys.argv[3]) if len(sys.argv) > 3 else Path("/tmp/video_frames")
    out_dir.mkdir(parents=True, exist_ok=True)

    info = probe(video)
    print(f"duration {info['duration']:.1f}s  {info['width']}x{info['height']}  "
          f"{info['fps']:.0f} fps")

    frames = []
    for i in range(count):
        t = info["duration"] * (i + 0.5) / count
        frame_path = out_dir / f"frame_{i:02d}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-ss", f"{t:.2f}",
                        "-i", video, "-frames:v", "1", str(frame_path)],
                       check=True)
        img = Image.open(frame_path)
        frames.append(img)
        print(f"frame {i} at {t:.1f}s  palette: {', '.join(palette(img))}")

    thumb_w = 270
    thumbs = [f.resize((thumb_w, int(thumb_w * f.height / f.width))) for f in frames]
    sheet = Image.new("RGB", (thumb_w * len(thumbs), thumbs[0].height))
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, (i * thumb_w, 0))
    sheet_path = out_dir / "contact_sheet.jpg"
    sheet.save(sheet_path, quality=88)
    print(f"contact sheet: {sheet_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
