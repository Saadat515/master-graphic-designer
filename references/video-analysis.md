# Analyzing a reference reel and rebuilding it

## Extract evidence first
- Run `scripts/video_frames.py <video> <count>` to extract evenly spaced frames, a contact sheet and per-frame palettes. Judge from frames, not memory of the clip.
- Get duration, dimensions, frame rate and shot count. Estimate average shot length and name the fastest and slowest sections.
- Transcribe speech and list on-screen text in order. The text sequence is the argument.

## Read the system
- Style: name the lineage from the taxonomy and the motion-reel styles reference, with the traits that earn it.
- Visual system: grid, hierarchy, type pairing, measured palette, accent logic, imagery treatment, grain.
- Motion grammar: hook, entrance curves, overshoot, stagger, transitions, camera movement, follow-through.
- Rhythm: tempo, cut placement against beats, holds, where the pace tightens and releases.
- Psychology: scroll stopper, persuasion arc, retention design, share trigger.

## Reverse-engineer into a build
- First choose the reference mode with the user (see reference-modes-safe-zones.md): language mode for a coherent original design language, frame-accurate mode for mixed-style Instagram/TikTok references or a closest-possible rebuild. Recommend one with evidence; user decides and the decision is recorded in the brief (`mode_decision`).
- Shot list with time ranges, framing, camera, text and motion per shot. Frame-accurate mode: frame numbers, normalized text boxes, font-size fractions, entrance frames/easing per element, and a reference-shot → user-footage mapping table.
- Recipe: palette hex values, fonts, spacing rules, easing curves, stagger offsets, sound layers.
- Mark each asset stock, AI generated or hand-built, with licence limits.
- Language mode: adapt, do not copy — keep the grammar, change topic, hook, surface and ending. Frame-accurate mode: measured structure/timing transfers to the user's own footage and wording; reference assets, text/wording, logos, captions and music never copy verbatim (rights attestation in the brief JSON).
- Apply platform safe zones (top ID/search, right like/comment rail, bottom caption/music) and the face no-go zone; storyboard previews show safe-frame and face-box overlays (face box manually correctable on the board, corrections write back and re-validate). Record the safe-zone template id/version/verified date. Emit the versioned brief JSON (assets/brief.schema.json — the input contract for storyboard-first and the render adapter) and pass scripts/brief_validate.py before storyboard/render.
- End with the smallest first build and what to test before polishing.

## Building from a named style or a text script
- A named style is a system, not a filter. Expand it with the motion-reel styles reference before writing a single shot.
- A text script becomes shots by beats: one idea per shot, hook line first, closing line last, typography only on key lines.
- State format and exact size before generating any stills, and lock one approved style anchor before batching a set.
