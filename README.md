# Master Graphic Designer

A Claude skill that analyzes and reverse-engineers any edit, reel, poster or graphic work, then builds motion reels from a named style, a text script or a reference video.

Give it a reference reel and it first asks which mode you want — language mode (extract the reference's design language, execute it originally) or frame-accurate mode (measure every shot numerically and rebuild that structure on your own footage; no verbatim assets, text, logos or music) — recommends one from the evidence, records your decision, then extracts frames, measures the palette, names the style and motion grammar, reads the audience psychology, and turns the structure into a buildable brief. Vertical Instagram/TikTok output respects platform safe zones (clear of the top ID/search, right like/comment rail, bottom caption/music) and a face no-go zone (text never over a subject's face; the face box is shown on storyboard panels and manually correctable). Give it a style name such as Swiss, Bauhaus, brutalist or minimal luxury and it expands the name into grid, type, palette, motion grammar, rhythm and sound before writing a single shot. Give it a text script and it breaks the script into beat-timed shots.

## What is inside
- `SKILL.md` — the method: read the work, measure before naming, decode the system, read the psychology, build from a style or script, reverse-engineer into a brief.
- `references/style-taxonomy.md` — print, graphic and motion lineages with diagnosis checks.
- `references/motion-reel-styles.md` — named styles translated into buildable reel systems: Swiss, Bauhaus, brutalist, minimal luxury, editorial, retro soft branding, kinetic typography, SaaS film, spec spot, map animation, real-estate reel.
- `references/video-analysis.md` — extracting evidence from a reference reel and rebuilding its grammar without copying its surface.
- `references/audience-psychology.md` — scroll stoppers, persuasion arc, retention design, red flags.
- `scripts/palette.py` — measured color palette, dimensions, brightness and saturation from any image.
- `scripts/video_frames.py` — frames, contact sheet and per-frame palettes from any video file. Requires ffmpeg and Pillow.
- `references/reference-modes-safe-zones.md` — language vs frame-accurate mode choice, Instagram/TikTok safe-zone templates (versioned, with verified date), and the face no-go zone.
- `assets/brief-template.md` — a fixed brief structure with measured palette values.
- `assets/brief.schema.json` + `assets/brief-example.json` — the versioned machine-readable brief contract consumed by storyboard-first and the render adapter.
- `scripts/brief_validate.py` — validates a brief JSON: schema version, recorded mode decision, verbatim-copy attestation, safe-zone template version/date, palette shares, shot timing, safe-rect containment, face-box overlap.

## Install
```bash
npx skills add Saadat515/master-graphic-designer -g -a claude-code
```

## Scripts
```bash
python3 scripts/palette.py poster.jpg 6
python3 scripts/video_frames.py reference-reel.mp4 8
python3 scripts/brief_validate.py brief.json
```

## License
MIT
