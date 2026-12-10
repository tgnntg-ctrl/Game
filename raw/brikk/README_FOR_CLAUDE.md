# KAITO — Developer Integration Guide (Character ID 001: Brikk — Rare / BASE)

## Overview
This package contains the 10 approved BASE visual assets for **Character ID 001: Brikk (Rare)** produced under **KAITO Visual Production Override V7.0** (Minimal Character Animation + High-Quality Combat VFX).

## Directory Structure
- `sprites/` — Gameplay Pixel Sprite Master (1F) and minimal combat animations (`idle_4f`, `attack_3f`, `skill_4f`, `ultimate_4f`) on `#00FF00` chroma-key background.
- `vfx/` — Separate combat VFX sheets (`attack_3f`, `skill_6f`, `ultimate_8f`) and looping defensive status barrier (`crystal_barrier_loop_4f_v02`).
- `portraits/` — High-resolution Japanese anime character portrait (`RGBA` transparent PNG).
- `ASSET_MANIFEST.json` — Machine-readable asset registry with frame counts, anchors, blend modes, and SHA-256 hashes.
- `CHARACTER_SPEC.json` — Locked visual identity, color palette, weapon definitions, and combat skill kit.
- `QC_REPORT.md` — Visual and automated technical inspection report.

## Critical Engine Integration Rules
1. **Crystal Barrier V2 (`vfx/vfx_001_brikk_crystal_barrier_loop_4f_v02.png`):**
   - **Blend Mode:** `ADDITIVE` (Additive blending removes the `#000000` background cleanly in-engine while preserving translucent cyan crystal facets and highlights; do NOT chroma-key black or apply opaque rendering).
   - **Anchor / Pivot:** `CENTER` (Align directly over the target character's center torso).
   - **Playback:** `LOOP` at `150ms` per frame (600ms full cycle).
   - **Layering:** Composite with hollow interior visibility so the protected character sprite remains fully readable inside the oval energy field.
2. **Sprite Chroma Keying:**
   - Strip `#00FF00` background using nearest-neighbor / crisp alpha thresholding to preserve hard 32-bit pixel edges.
   - Anchor all character sprites at `bottom_center` (`ground_baseline`).
3. **Engine-Driven Motion (V7.0):**
   - Walking, Dash, Hit, Guard, Death, and Victory sprite sheets are intentionally omitted per V7.0. Use engine Position Tween, Dash Trail, Hitstop, and Recoil shaders/transforms on the provided attack/idle poses.