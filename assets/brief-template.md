# Brief: <title>

## Core idea
One sentence. What the piece proves or makes the viewer feel.

## Reference mode
Language (extract design language, original execution) or frame-accurate
(measured shot structure applied to user footage). Record the decision:
recommended mode + evidence (coherent original language, or mixed styles),
chosen mode, chosen by the user, date. Frame-accurate: no verbatim copy of
reference assets, text/wording, logos, captions or music — structure only
(rights attestation in the brief JSON, all flags false).
Frame-accurate briefs add the reference-shot → user-footage mapping table and
per-shot measurements (cut frames, text box/size, entrance frames, easing).

## Format
Dimensions, duration, platform, language, voiceover or silent.

## Safe zone and face zone
Platform (instagram / tiktok / both) and insets px: top ___ bottom ___
left ___ right ___ (1080×1920 union defaults: 260 / 500 / 64 / 200).
Safe-zone template id ___ version ___ verified against live app UI on ___.
Per shot with a face: normalized face box + source (detected / manual /
manually-corrected); no text/element over the expanded face box. Storyboard
previews show safe-frame + face-box overlays; the face box is visible and
manually correctable on the board, corrections write back to the brief and
re-validate before lock.

## Script or copy
Hook line first, closing line last. Mark the lines that become on-screen typography.

## Shot list or layer list
- 0 to 5s: subject, framing, camera, text.
- Continue in time order. One subject per shot.

## Numbers (fill every one; no qualitative-only brief)
- Canvas: ___x___ px, ___ fps, ___ s total
- Grid: ___ columns, margin ___ px, gutter ___ px
- Type: headline ___ px / weight ___, body ___ px, tracking ___, leading ___
- Palette: hex + share % + role (background/support/accent) + contrast vs background
- Tempo: ___ BPM or beat = ___ frames; entrance ___ frames, stagger ___ frames, hold ___ frames
- Safe zones: top ___ px, bottom ___ px, left ___ px, right ___ px
- Machine-readable brief JSON, schema_version ___ (assets/brief.schema.json), validated by scripts/brief_validate.py: ___ — this JSON is the input contract for storyboard-first and the render adapter; prose numbers must match it.

## Visual recipe
Palette with hex values from the palette script, two fonts maximum, accent color, grain and texture, negative-space rule.

## Motion recipe
Pacing, transition types, text animation, easing character, sound layers, music character.

## Sourcing and rights
Mark each asset stock, AI generated or hand-built. Note watermark and licence limits for client or commercial use.

## Engine handoff (when a render engine builds it)
Engine name, canvas/fps/duration, fonts by exact name + text direction, palette hex + role, locked storyboard version. Engine input is the locked storyboard + this brief only.

## First build step
The smallest version to make first, and what to test before polishing.
