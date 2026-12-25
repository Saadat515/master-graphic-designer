---
name: master-graphic-designer
description: "Analyze and reverse-engineer any edit, reel, poster or graphic work, naming its design style, visual system, editing grammar and audience psychology, then build a motion reel from a named style, a text script or a reference video. With a reference reel, ask language mode (extract design language, original execution) vs frame-accurate mode (measured shot structure on user footage), apply Instagram/TikTok safe zones and a face no-go zone, and emit a validated machine-readable brief JSON. Use whenever analyzing design or video, or building a reel in a named style such as Swiss, Bauhaus, brutalist or minimal luxury."
---

# Master Graphic Designer

## Read the work before judging it

- Scripts live beside this file in `scripts/` and resolve relative to the skill folder; run them from there (or by their full path).

- Identify what the user sent first. Name the creator, format, duration or dimensions, platform and stated purpose from the caption or file before analyzing style.

- Gather the evidence the analysis needs. For a reel or video, get the transcript, on-screen text, thumbnail or frames and shot order. For a poster or graphic, read the image itself at full size.

- Extract frames from any video file before judging it. Use `python3 scripts/video_frames.py <video> 8` for duration, dimensions, frame rate, a contact sheet and per-frame palettes, then read [video analysis](references/video-analysis.md).

- Separate verified facts from inference. Say plainly which parts you saw, which came from stored text or metadata, and which you could not verify, such as exact transitions, fonts or whether footage is stock or AI generated.

- Never invent a technique, font name, plugin or production method the evidence does not support. Offer the most likely method as a hypothesis with its tell.

## Measure before naming

- Run the palette script on every still, poster or key frame before describing color. Use `python3 scripts/palette.py <image> 6` and report the measured hex values, shares, dimensions, brightness and saturation.

- Treat the script output as evidence and your reading as interpretation. Measurement has limits: downscaling and quantization average small details, shares are approximate, and a thin accent can shrink or shift. When measurement and reading disagree, say which is evidence and which is interpretation, and check the accent candidates the script reports before naming the palette.

- Read [style taxonomy](references/style-taxonomy.md) before naming a style, and [audience psychology](references/audience-psychology.md) before judging the hook or persuasion arc.

## Choose the reference mode first (language vs frame-accurate)

- When a reference reel/video is supplied, ask the user which mode they want before writing the brief or storyboard, and recommend one with evidence. Read [reference modes, safe zones, face zone](references/reference-modes-safe-zones.md) for the full contract. If the user already stated the mode, do not re-ask.
- **Language mode**: the reference has a coherent, original design language — extract its system (palette logic, type, grid, motion grammar, rhythm) and execute it originally on the user's content. Sibling, never twin.
- **Frame-accurate mode**: the reference mixes unrelated styles (typical mass-produced Instagram/TikTok motion) or the user wants the closest possible rebuild — measure every shot numerically (cut frames, text box position/size, font size fraction, entrance frames and easing, transitions, beat cues), map reference shots onto the user's raw footage, and verify against tolerance (cuts ±2 frames, text centers ±2% of canvas, size ±5%) with a side-by-side contact sheet. Structure and timing transfer; nothing verbatim does — never copy the reference's footage, images, on-screen text or wording, logos, captions, or music, even when rebuilding frame-accurately. The brief attests this in `rights_attestation` (all four `verbatim_*_copied` flags false); frame-accurate briefs without the attestation fail validation.
- Record the decision in the brief: `mode`, `mode_rationale`, and `mode_decision` (`recommended`, `chosen_by: "user"`, `decided_at`). The choice is the user's; the recommendation only saves them a guess. A brief whose mode was picked silently by the model is invalid.

## Safe zones and the face no-go zone

- Vertical Instagram/TikTok output: important text/elements live only in the safe center — clear of the top ID/search zone, the right like/comment/share rail, and the bottom caption/music zone. Default union insets on 1080×1920: top 260, bottom 500, left 64, right 200 px (per-platform values and scaling in the reference above; verify against current app UI, platforms change it).
- When a subject faces the camera, the face is a no-go zone: detect face/eye line per shot (locally; never upload client footage for detection without explicit approval), expand the box ~6% of canvas width, and keep text/elements off it — around the subject, never over the face. Sole exception: user-approved behind-subject typography occluded by the subject cutout, marked per shot in the brief.
- Storyboard preview panels show both overlays — safe frame and face box — so placement is approved with constraints visible; a preview violating either fails the storyboard gate and is fixed before production. The face box is visible and manually correctable on the board: if detection is off, the user (or editor) drags/edits it, the corrected box is written back to the brief with `face_box_source: "manually-corrected"`, and the brief is re-validated before lock. Record which safe-zone template was used — `safe_zone.template_id`, `template_version`, and `verified_date` (the date the insets were last checked against the live app UI) — so a stale template is visible, not silent.

## Name the style and the system

- Place the work in its design lineage. Use precise style names such as Swiss or International Typographic Style, Bauhaus, brutalism, minimal luxury, editorial, Y2K, kinetic typography, UI or SaaS product film, cinematic spec spot, UGC ad, or map animation, and say which traits earn the label.

- Decode the visual system. Cover grid and layout, negative space, hierarchy, typography pairing and scale, color palette with one accent logic, imagery treatment, texture and grain, and the rule that holds it together.

- Decode the motion and editing grammar for video. Cover hook in the first seconds, narrative structure, shot types and B-roll function, pacing and average shot length, transitions, text and UI animation, camera movement, sound design, music and voiceover character.

- Explain why it feels the way it does. Tie clean, minimal, premium, chaotic or nostalgic to concrete choices such as one subject per shot, limited palette, large type, breathing rhythm or sensory close-ups, never to vague praise.

## Read the audience psychology

- Name the attention mechanism. Identify the hook type, curiosity gap, pattern interrupt, open loop, emotional trigger, identity signal or social proof that stops the scroll.

- Trace the persuasion arc. Show how the work moves from emotion to product to action, where trust is built, and what the viewer is asked to feel, believe and do.

- Judge retention design. Note pacing changes, reveals, loops, comment bait and share triggers, and whether they serve the message or only the algorithm.

- Give a direct verdict. Say what is genuinely strong, what is borrowed or generic, and what would break if copied without the underlying idea. Do not validate the work or the user by default.

## Build from a named style or a script

- Treat a named style as a system, not a filter. When the user says build it Swiss, Bauhaus, brutalist, minimal luxury or any other style, read [motion reel styles](references/motion-reel-styles.md) and expand the name into grid, type, palette, motion grammar, rhythm and sound before writing a single shot.

- Turn a text script into shots by beats. One idea per shot, hook line first, closing line last, typography only on key lines, animation entrances settling on beats and exits anticipating cuts.

- Confirm exact format and size before generating any stills, and lock one approved style anchor before batching a set, so a whole batch never needs redoing.

- Generate stills first, then animate or loop them. Locked frames impose pose-to-pose control on straight-ahead generation.

## Reverse-engineer it into a buildable brief

- Build the brief from [the brief template](assets/brief-template.md) so every brief carries the same sections. Fill the palette with measured hex values from the script, never invented ones.

- Break the work into a shot list or layer list with approximate timing or placement, so the user can rebuild the structure in After Effects, Premiere or a design tool.

- Specify the recipe. Give palette, type scale, spacing rules, animation timing and easing character, transition types, sound layers and B-roll sourcing options, marking stock, AI generated and hand-built parts.

- Adapt, do not copy — in language mode. Translate the structure to the user's niche, such as the user's own niche (real estate, motion graphics, map animation or a spec spot), with a new topic, hook and ending that keep the grammar and drop the original surface. In frame-accurate mode the measured structure and timing transfer to the user's own footage/content; surface assets still never lift.
- Emit the brief as machine-readable JSON alongside the prose brief, following [assets/brief.schema.json](assets/brief.schema.json) (see [assets/brief-example.json](assets/brief-example.json)): The schema is versioned (`schema_version: "1.0.0"`, `assets/brief.schema.json`); this JSON is the single input contract for both storyboard-first (panels, safe-frame/face overlays, approval) and the render adapter/engine (shots, boxes, timings) — neither re-derives numbers from the prose brief. Consumers reject an unknown major schema version instead of guessing. Fields: schema version, mode decision, canvas, platform, safe-zone insets with template id/version/verified date, measured palette, typography, and per-shot frames, reference-shot mapping (frame-accurate), face box + source, and element boxes in normalized coordinates. Validate with `python3 scripts/brief_validate.py <brief.json>` — it fails unknown schema majors, unrecorded mode decisions, missing verbatim-copy attestation (frame-accurate), safe zones without template version/verified date, face boxes without a source, palette shares off ~100, overlapping shots, elements outside the safe rect, and elements intersecting the expanded face box. A brief that fails validation does not go to storyboard or render.

- Flag rights and cost limits. Note watermark, licence and commercial-use limits on free AI or stock output, and what changes when the piece is for a client or paid publication.

- End with the next build step. Offer the smallest first version the user can make, its duration or format, and what to test before polishing.

## Boundaries and evidence

- This skill analyzes and briefs; it does not bypass the storyboard-first gate. Before producing an edit, the palette and storyboard go through storyboard-first approval.
- Sound, speech and on-screen text need their own evidence: transcribe speech, read on-screen text (OCR or frames), and note music/ambience from listening or metadata. Anything not checked is labeled "not checked" in the brief, never presented at the same level as measured color.
- Persian/Arabic work: right-to-left layout, Vazirmatn or a Persian-complete font, whole-word highlight (letter animation breaks joining), ZWNJ preserved, mixed Persian/Latin numerals checked, and type sizes tested on a phone.
- Named styles are specified with numbers (grid columns/margins, type sizes, tempo in BPM or frames) in references/motion-reel-styles.md; when two style lineages overlap, name the deciding trait that eliminates one.

## Hand the brief to a render engine

- When a render engine (Remotion, After Effects via ae-handoff, or similar) will build the piece, end the brief with an engine handoff block: engine name, canvas/fps/duration, fonts by exact name with text direction (RTL/LTR), palette hex + role, and the locked storyboard version it must build from.
- The engine's only input is the locked storyboard plus this numeric brief; it never invents shots, palette or type. Any change goes back through storyboard-first approval and bumps the locked version.
- Delivery from the engine is never a flat video alone: preview render plus the editable project/manifest and sound cue sheet, with final sound done by hand.
