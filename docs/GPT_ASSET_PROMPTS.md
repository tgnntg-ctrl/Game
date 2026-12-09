# Prompt pack for generating character assets with ChatGPT (example: KAITO)

How to use it: start a new ChatGPT conversation, **attach the character's reference images (one per form)**, paste the whole MASTER PROMPT below, then let it work through the list one item at a time.
If anything comes out wrong (outfit changed, wrong frame count, frames overlapping), make it regenerate that image before zipping.

The game reads files using exactly the folder and file names given here (`tools/build_kaito.py` / the intake pipeline).

---

## MASTER PROMPT (copy everything)

```text
You are producing game sprite assets for a 2D pixel-anime auto-battler.
Character: KAITO — RARE, front-line Fighter, element Wind/Lightning.
The attached images are the ONLY design reference. Keep face, hair, outfit, colors and weapon IDENTICAL in every image of the same form. Never redesign, never swap costumes between forms.

FORMS
- BASE: young wandering swordsman, dark navy outfit, purple scarf, headband, ONE katana. Ultimate: "Tempest Edge".
- EVO: same boy, upgraded gold-trimmed coat, blue scarf, TWIN blades. Ultimate: "Twin Gale Tempest".
- MAX: sovereign armor, gold crown, feathered cape, ONE huge lightning "stormblade". Ultimate: "Heaven-Splitting Storm Edge".

GLOBAL RULES FOR EVERY ANIMATION STRIP
1. Canvas 1536x1024 landscape, PNG. Frames in ONE single horizontal row across the vertical middle.
2. Exactly the frame count requested. Frames are evenly spaced, each in its own equal-width invisible cell, with a wide empty gap between cells. Nothing (hair, cape, weapon, effect) may cross into a neighbouring cell.
3. Character faces RIGHT, full body, same scale in every frame and in every file of the same form.
4. Feet stand on the SAME horizontal baseline in every frame (only jump/airborne frames leave it).
5. Character sheets: background is ONE flat solid pure green #00FF00 — no gradient, no floor, no cast shadow, no dust, no light rays, no vignette.
6. Character sheets contain NO visual effects: no glow, no aura, no slash trails, no sparks, no motion blur, no afterimages. Character and weapon only.
7. Crisp pixel-art look: clean dark 1px outline around the whole silhouette, hard edges, no soft glow or blur on the outline, no anti-aliased halo, no green-tinted edges.
8. No text, numbers, labels, frame borders, grids or watermarks anywhere.
9. Effect (VFX) sheets: background is ONE flat solid pure BLACK #000000, effect only (no character), bright cyan/white energy suitable for additive blending.
10. Single images (profile, cut-in, icons): flat pure green #00FF00 background, subject fully inside the canvas with margin (never crop head, hands, weapon or cape).

FILE NAMING: kaito_<form>_<action>_<N>f[_hitK].png
  <form> = base | evo | max, N = frame count, K = the frame (1-based) where the blade/attack CONNECTS.

========== ANIMATIONS — make these for EACH form (base, evo, max) ==========
Put them in folder <form>/anim/

1. kaito_<form>_idle_6f.png — breathing stance, LOOP: frame 6 flows back into frame 1.
   1 neutral, 2 inhale chest up, 3 top, 4 exhale, 5 settle, 6 neutral (≈ frame 1).
2. kaito_<form>_fidget_6f.png — idle flourish, starts and ends in the idle pose.
   1 idle, 2 glance aside, 3 spin/adjust weapon, 4 hold, 5 return, 6 idle.
3. kaito_<form>_walk_8f.png — walk cycle, LOOP, moving right in place.
4. kaito_<form>_run_8f.png — run cycle, LOOP, leaning forward, in place.
5. kaito_<form>_attack_8f_hit5.png — basic attack.
   1 stance, 2 lean in, 3 dash, 4 wind-up, 5 SLASH CONNECTS (blade fully extended), 6 follow-through, 7 recover, 8 stance.
6. kaito_<form>_skill2_8f_hit5.png — secondary skill: a stronger spinning slash.
   1 stance, 2 crouch, 3 spin start, 4 spin, 5 SPIN SLASH CONNECTS, 6 spin end, 7 recover, 8 stance.
7. kaito_<form>_ulta_6f.png — ultimate part A (charge): 1 stance, 2 raise weapon, 3 power up pose, 4 crouch, 5 leap/launch, 6 peak.
8. kaito_<form>_ultb_6f_hit2.png — ultimate part B (strike): 1 descend, 2 ULTIMATE STRIKE CONNECTS, 3 impact hold, 4 follow-through, 5 recover, 6 stance.
   (EVO: crossing twin-blade X strike. MAX: stormblade raised to the sky then split downward. BASE: one huge horizontal draw slash.)
9. kaito_<form>_hit_4f.png — getting hit: 1 flinch, 2 knocked back, 3 stagger, 4 recover to stance.
10. kaito_<form>_dodge_6f.png — sidestep/backflip dodge and land back in stance.
11. kaito_<form>_guard_4f.png — 1 stance, 2 raise weapon to block, 3 block hold, 4 lower.
12. kaito_<form>_victory_8f.png — win pose; frame 8 is a final pose that can be held.
13. kaito_<form>_defeat_6f.png — falls down; frame 6 lying flat on the baseline.

========== EVOLUTION (attach both forms' references) ==========
Folder evolve/  — green background, character only (no glow, the game adds light):
- kaito_base_to_evo_a_6f.png  BASE powers up (frames 1-6)
- kaito_base_to_evo_b_6f.png  transformation finishes as EVO (frames 1-6)
- kaito_evo_to_max_a_6f.png
- kaito_evo_to_max_b_6f.png

========== VFX — for EACH form, BLACK background ==========
Folder <form>/vfx/ , 8 frames each, effect centered in its cell:
- kaito_<form>_vfx_slash_8f.png  — slash arc for the basic attack (small spark → full crescent → fading wisps)
- kaito_<form>_vfx_burst_8f.png  — impact burst for the ultimate (flash → spikes → expanding ring → fade)
- kaito_<form>_vfx_aura_8f.png   — ground aura ring for charging (thin ring → swirling wind column → fade)
Colors: BASE cyan wind, EVO cyan+blue twin-cross wind, MAX cyan+white lightning storm.

========== SINGLE IMAGES — for EACH form, GREEN background ==========
Folder <form>/single/
- kaito_<form>_profile.png  — 1024x1024, full body, front/3-4 view, standing heroic pose.
- kaito_<form>_cutin.png    — 1536x1024, dynamic waist-up action pose for the ultimate banner, face in upper third, nothing cropped.
- kaito_<form>_face.png     — 1024x1024, head-and-shoulders portrait, neutral confident expression.
- kaito_<form>_icon_basic.png, kaito_<form>_icon_skill2.png, kaito_<form>_icon_ult.png — 1024x1024 square skill icons, symbol only, no text.

========== QUALITY CHECK BEFORE PACKAGING ==========
For every file verify: correct frame count; frames do not touch or overlap; same costume as the reference for that form; character faces right; feet on one baseline; background is the exact flat color (#00FF00 or #000000) with no shadow; no text. Regenerate any file that fails.

========== PACKAGING: TWO ZIP FILES ==========
Do not resize or recompress images; keep the original PNGs.
KAITO_Part1.zip  →  MANIFEST.txt + base/anim/* + evo/anim/* + max/anim/*
KAITO_Part2.zip  →  MANIFEST.txt + evolve/* + base/vfx/* evo/vfx/* max/vfx/* + base/single/* evo/single/* max/single/*
If a zip would exceed 25 MB, split it further (KAITO_Part1a.zip, KAITO_Part1b.zip …) — keep the same folders so the parts can be merged.

MANIFEST.txt (same full list in every zip), one line per file:
path | form | action | frames | hit_frame | background | loop
e.g.
base/anim/kaito_base_attack_8f_hit5.png | base | attack | 8 | 5 | green | no
base/anim/kaito_base_idle_6f.png | base | idle | 6 | - | green | yes
base/vfx/kaito_base_vfx_slash_8f.png | base | vfx_slash | 8 | - | black | no
```

---

## Summary for the developer (how the pipeline reads it)
- `anim/` → slice into equal-width cells (`frames` from the file name), shared foot anchor taken from the baseline; loop only for idle/walk/run.
- `_hitK` → frame `impact` = K-1 (0-based); damage lands in the middle of that frame.
- `ulta` + `ultb` → joined into a single `skill` (impact = 6 + K-1); `evolve a+b` → `evolve`.
- `vfx/` black background → drawn with additive blending (`lighter`), no chroma key needed.
- Total per form: 14 animation files + 3 VFX + 6 single images; plus 4 evolve files per character.
