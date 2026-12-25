#!/usr/bin/env python3
"""Validate a master_graphic_designer brief JSON.

Checks beyond JSON shape (see assets/brief.schema.json, schema_version 1.0.0;
the brief JSON is the input contract for storyboard-first and the render
adapter, so unknown major versions are rejected, not guessed):
- mode is language | frame-accurate, with a recorded user decision
  (mode_decision: recommended, chosen_by=user, decided_at)
- frame-accurate: shots carry reference_shot and rights_attestation confirms
  no verbatim reference assets/text/logos/music were copied
- safe_zone carries template_id, template_version and verified_date
  (warns when the template was verified over 90 days ago)
- palette shares sum to ~100
- shots are in order, non-overlapping, end > start
- every text/graphic/logo/caption element box sits inside the platform
  safe rect (canvas minus safe_zone insets)
- face boxes carry face_box_source (detected|manual|manually-corrected);
  the box is visible and manually correctable on the storyboard
- no element box intersects a shot's face box expanded by face_padding_frac
  (unless element.behind_subject is true: user-approved occluded type)

Usage: brief_validate.py <brief.json>
Exit 0 = valid, 1 = errors listed, 2 = unreadable input.
"""
import datetime
import json
import sys


def overlaps(a, b):
    return not (a["x"] + a["w"] <= b["x"] or b["x"] + b["w"] <= a["x"]
                or a["y"] + a["h"] <= b["y"] or b["y"] + b["h"] <= a["y"])


def main(path):
    try:
        with open(path, encoding="utf-8") as f:
            brief = json.load(f)
    except Exception as e:  # noqa: BLE001
        print(f"ERROR: cannot read {path}: {e}")
        return 2

    errors, warnings = [], []
    for key in ("schema_version", "title", "mode", "mode_decision", "canvas",
                "platform", "safe_zone", "palette", "shots"):
        if key not in brief:
            errors.append(f"missing required field: {key}")
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1

    version = str(brief["schema_version"])
    if version.split(".")[0] != "1":
        errors.append(f"unknown major schema_version {version!r} — this validator "
                      "understands 1.x; do not guess at a newer contract")

    mode = brief["mode"]
    if mode not in ("language", "frame-accurate"):
        errors.append(f"mode must be language|frame-accurate, got {mode!r}")
    if not brief.get("mode_rationale"):
        warnings.append("mode_rationale empty — record why this mode was chosen")
    decision = brief.get("mode_decision") or {}
    if decision.get("chosen_by") != "user":
        errors.append("mode_decision.chosen_by must be 'user' — the model recommends, "
                      "the user decides; record the choice")
    if decision.get("recommended") not in ("language", "frame-accurate"):
        errors.append("mode_decision.recommended must be language|frame-accurate")
    if not decision.get("decided_at"):
        errors.append("mode_decision.decided_at missing (YYYY-MM-DD)")

    if mode == "frame-accurate":
        att = brief.get("rights_attestation") or {}
        for flag in ("verbatim_assets_copied", "verbatim_text_copied",
                     "verbatim_logos_copied", "verbatim_music_copied"):
            if att.get(flag) is not False:
                errors.append(f"rights_attestation.{flag} must be false — frame-accurate "
                              "copies structure/timing only, never verbatim surface")

    total_share = sum(p.get("share", 0) for p in brief["palette"])
    if not 95 <= total_share <= 105:
        errors.append(f"palette shares sum to {total_share}, expected ~100")

    canvas, sz = brief["canvas"], brief["safe_zone"]
    for key in ("template_id", "template_version", "verified_date"):
        if not sz.get(key):
            errors.append(f"safe_zone.{key} missing — record which safe-zone template "
                          "version was used and when it was verified against the live UI")
    if sz.get("verified_date"):
        try:
            verified = datetime.date.fromisoformat(sz["verified_date"])
            age = (datetime.date.today() - verified).days
            if age > 90:
                warnings.append(f"safe_zone template verified {age} days ago "
                                f"({sz['verified_date']}) — re-check against current app UI")
            if age < 0:
                errors.append("safe_zone.verified_date is in the future")
        except ValueError:
            errors.append(f"safe_zone.verified_date not YYYY-MM-DD: {sz['verified_date']!r}")
    safe = {  # normalized safe rect
        "x": sz["left"] / canvas["width"],
        "y": sz["top"] / canvas["height"],
        "w": 1 - (sz["left"] + sz["right"]) / canvas["width"],
        "h": 1 - (sz["top"] + sz["bottom"]) / canvas["height"],
    }
    if safe["w"] <= 0 or safe["h"] <= 0:
        errors.append("safe_zone insets leave no safe rect on this canvas")
    pad = brief.get("face_padding_frac", 0.06)

    prev_end = 0
    for shot in brief["shots"]:
        sid = shot.get("id", "?")
        if shot["end_frame"] <= shot["start_frame"]:
            errors.append(f"shot {sid}: end_frame <= start_frame")
        if shot["start_frame"] < prev_end:
            errors.append(f"shot {sid}: overlaps previous shot")
        prev_end = max(prev_end, shot["end_frame"])
        if mode == "frame-accurate" and not shot.get("reference_shot"):
            errors.append(f"shot {sid}: frame-accurate mode requires reference_shot mapping")

        face = shot.get("face_box")
        if face and shot.get("face_box_source") not in ("detected", "manual", "manually-corrected"):
            errors.append(f"shot {sid}: face_box needs face_box_source "
                          "(detected|manual|manually-corrected) — the box is shown and "
                          "manually correctable on the storyboard, provenance included")
        expanded = None
        if face:
            expanded = {"x": face["x"] - pad, "y": face["y"] - pad * canvas["width"] / canvas["height"],
                        "w": face["w"] + 2 * pad,
                        "h": face["h"] + 2 * pad * canvas["width"] / canvas["height"]}
        for el in shot.get("elements", []):
            box = el["box"]
            label = f"shot {sid} {el.get('kind', 'element')} {el.get('text', '')!r}"
            if (box["x"] < safe["x"] - 1e-9 or box["y"] < safe["y"] - 1e-9
                    or box["x"] + box["w"] > safe["x"] + safe["w"] + 1e-9
                    or box["y"] + box["h"] > safe["y"] + safe["h"] + 1e-9):
                errors.append(f"{label}: outside {brief['platform']} safe zone "
                              f"(safe x {safe['x']:.3f}..{safe['x']+safe['w']:.3f}, "
                              f"y {safe['y']:.3f}..{safe['y']+safe['h']:.3f})")
            if expanded and overlaps(box, expanded) and not el.get("behind_subject"):
                errors.append(f"{label}: intersects face no-go zone (expanded face box)")

    for w in warnings:
        print("WARN: " + w)
    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        print(f"INVALID: {len(errors)} error(s)")
        return 1
    print(f"VALID: {brief['title']} (schema={version}, mode={mode}, platform={brief['platform']}, "
          f"{len(brief['shots'])} shots, safe rect x {safe['x']:.3f}..{safe['x']+safe['w']:.3f} "
          f"y {safe['y']:.3f}..{safe['y']+safe['h']:.3f})")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
