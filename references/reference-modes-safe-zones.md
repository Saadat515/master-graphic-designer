# Reference modes, platform safe zones, and the face no-go zone

Use this whenever a reference reel/video is supplied, and whenever the output
is a vertical Instagram Reel or TikTok. The mode choice happens **before** the
brief and before storyboard-first; the safe-zone and face rules apply in both
modes and are checked on storyboard preview frames, not after render.

## 1. Ask which mode — and recommend one

When a reference reel arrives, do not silently pick how closely to follow it.
Ask the user, in one short question, which of the two modes they want, and
give your recommendation with the evidence for it. If the user already stated
the mode, do not re-ask. Record the decision in the brief JSON: `mode`, `mode_rationale`, and
`mode_decision` with the mode you `recommended`, `chosen_by: "user"`, and
`decided_at`. The validator rejects a brief with no recorded user decision —
the model never silently picks the mode.

### Mode A — Language mode (extract the design language, execute originally)

- Extract the reference's design *system*: palette logic, type pairing and
  scale, grid, imagery treatment, motion grammar, rhythm, sound character,
  and the rule that holds it together.
- Execute that language originally on the user's content: new composition,
  new shot order, new hook and ending. The result should read as a sibling of
  the reference, never its twin.
- Recommend language mode when the reference has a coherent, original design
  language: one consistent palette/type/motion system across shots, a
  recognizable authorial signature, choices that clearly belong to one hand.
  Copying such a piece shot-for-shot would clone someone's signature; taking
  its language is both better craft and safer on rights.

### Mode B — Frame-accurate mode (measure every shot, rebuild the structure)

- Measure the reference numerically, shot by shot, then apply that measured
  structure to the user's raw footage. For every shot record:
  - cut in/out as frame numbers (not rounded seconds) and shot duration;
  - framing: subject scale and position, camera movement and its speed;
  - every text/element box: normalized position and size (fractions of
    canvas), font size as a fraction of canvas height, weight, alignment;
  - entrance/exit: start frame, duration in frames, easing character sampled
    from the movement (ease-out, overshoot amount, stagger between elements);
  - transition type and duration in frames; audio beats/cues per cut.
- Build a mapping table: reference shot → user footage segment, so the user's
  material fills the measured structure. Content, wording, assets and music
  are the user's own — structure and timing are what transfer. Never copy
  anything verbatim from the reference: no footage or images, no on-screen
  text or wording, no logos, no captions, no music. Frame-accurate means the
  measured skeleton is rebuilt with the user's own material, not that the
  reference's surface is cloned. The brief records this in
  `rights_attestation` (`verbatim_assets_copied`,
  `verbatim_text_copied`, `verbatim_logos_copied`,
  `verbatim_music_copied` — all `false`); the validator requires it in this
  mode.
- Verification targets: cuts within ±2 frames of the measured structure,
  text-box centers within ±2% of canvas, text size within ±5%. Verify with a
  side-by-side contact sheet (reference frame vs preview frame per shot)
  before the storyboard gate, and state where the user's footage forced a
  deviation.
- Recommend frame-accurate mode when the reference has no single design
  language — typical of mass-produced Instagram/TikTok motion reels that mix
  two or three unrelated styles in one piece — or when the user explicitly
  wants their raw footage rebuilt to feel as close to the reference as
  possible. There is no coherent language to extract, so fidelity to the
  measured structure is the honest goal.

### Recommendation heuristic

| Signal in the reference | Recommend |
|---|---|
| One palette/type/motion system, consistent across all shots | Language |
| Recognizable signature style of a creator/studio | Language |
| Two or more unrelated styles spliced together | Frame-accurate |
| Trend format / template look, generic type and effects | Frame-accurate |
| User says "like this" about the *feel* | Language |
| User says "like this" about the *exact structure/timing* | Frame-accurate |

Either way the user decides; the recommendation only saves them a guess.

## 2. Instagram / TikTok safe zones (vertical 1080×1920)

Platform UI covers parts of the frame: account ID and search at the top, the
like/comment/share rail on the right, caption, username and music line at the
bottom. Important text and elements live only in the safe center; background,
footage and decoration may bleed anywhere.

Default insets below are conservative working values for a 1080×1920 canvas —
platforms change their UI, so treat them as defaults to verify against the
current app, not official guarantees. Scale proportionally for other canvas
sizes. When one video ships to both platforms, use the union (the larger
inset on each side).

| Zone | Instagram Reels | TikTok | Union (both) |
|---|---|---|---|
| Top (ID, search, tabs) | 250 px | 180 px | **260 px** |
| Bottom (caption, music, CTA) | 420 px | 500 px | **500 px** |
| Right (like/comment/share rail) | 180 px | 190 px | **200 px** |
| Left margin | 60 px | 60 px | **64 px** |

Union safe rect on 1080×1920: x from 64 to 880, y from 260 to 1420.

Rules:

- Headlines, captions, logos, prices, CTAs and any element the viewer must
  read sit fully inside the safe rect — including their entrance/exit
  *settled* position; a slide-through the rail is fine only if it never
  rests there.
- Nothing important in the corners, tight to an edge, or under the right
  rail. Bottom-third captions are placed above the bottom inset, not at the
  frame edge.
- Every storyboard panel preview shows the safe frame as an overlay (toggle
  or drawn guide) so violations are visible at approval time. A preview with
  text under the UI zones fails the storyboard gate and is fixed before
  production, not after render.
- Record the platform and insets used in the brief JSON (`platform`,
  `safe_zone`) so storyboard-first, the render engine and the AE handoff
  inherit the same rect. Always record the template identity with the
  insets: `safe_zone.template_id` (e.g. `ig-tt-union-1080x1920`),
  `template_version`, and `verified_date` — the date these insets were last
  checked against the live Instagram/TikTok UI. Platforms move their UI;
  the version/date makes a stale template auditable instead of silent. The
  validator requires all three and warns when `verified_date` is over 90
  days old.

## 3. Face no-go zone

When a subject or character faces the camera, their face is a no-go zone:
text and graphic elements never sit on the face.

- Detect the face (and eye line) per shot — locally where possible (e.g.
  MediaPipe/OpenCV on the VM), never by uploading client footage without
  explicit approval. If the face moves within a shot, use the tracked box or
  the union of its positions for that shot.
- Expand the detected box by a padding of ~6% of canvas width on each side
  (about 64 px on 1080 wide) before testing overlap; text that merely grazes
  the forehead or chin still reads as "on the face".
- Place text/elements in the free space around the subject — above the head
  (inside the safe zone), beside the shoulders, or in a lower band above the
  bottom inset — and re-check after any punch-in or reframe, which moves the
  face.
- The one allowed exception is deliberate behind-subject typography, where
  the subject cutout occludes the text so no glyph is visible over the face;
  that needs the user's explicit approval per shot and is marked in the brief.
- Every storyboard panel with a face shows the face box overlay next to the
  safe frame, so the user approves placement with both constraints visible.
  The box is manually correctable on the board: detection misses (profile
  turns, occlusion, a second person) are fixed by dragging/editing the box
  at approval time, not by re-running detection and hoping. A corrected box
  is written back into the brief, its `face_box_source` becomes
  `"manually-corrected"`, and the brief is re-validated before the board can
  lock — a correction that pushes text onto the face fails like any other
  violation.
- Record per-shot face boxes (normalized coordinates) and their provenance
  in the brief JSON (`shots[].face_box`, `shots[].face_box_source`:
  `detected` | `manual` | `manually-corrected`); `scripts/brief_validate.py`
  fails a face box with no source, and any brief whose text/element boxes
  intersect an expanded face box or leave the safe rect.

## 4. The brief JSON is a versioned contract

`assets/brief.schema.json` is versioned (`schema_version`, currently
`1.0.0`). The emitted brief JSON is the single machine-readable input for
both downstream consumers:

- **storyboard-first** builds approval panels from it — shots, preview
  placement, safe-frame and face-box overlays, mode decision on record;
- **the render adapter/engine** (Remotion, Three.js, AE handoff) builds the
  piece from the same numbers — boxes, timings, palette, typography.

Neither consumer re-derives numbers from the prose brief. A consumer that
meets an unknown major `schema_version` stops and asks for a brief it
understands instead of guessing; minor/patch additions are backward
compatible. Validate every brief with `scripts/brief_validate.py` before it
goes to storyboard or render.
