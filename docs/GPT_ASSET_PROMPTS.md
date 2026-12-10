# Prompt pack: generating character assets with ChatGPT (complete edition)

How to use it:
1. Open a new ChatGPT chat and attach the character's reference images (one per form: BASE / EVO / MAX).
2. Paste the whole **MASTER PROMPT** below.
3. ChatGPT generates the images in the order of the CHECKLIST, one at a time, checking each against the QC rules.
4. Once it's done, have it package everything into 2 zips as described in the PACKAGING section.

Every image in this list is used somewhere in the game (see the table at the end). Nothing may be missing, or that spot in the game will show an empty slot or a fallback image instead.

---

## MASTER PROMPT (copy all of it into ChatGPT)

```text
ROLE
You are a sprite artist producing production-ready game assets. Your output is cut automatically by a script, so the layout rules below are HARD requirements, not style suggestions. If an image breaks any rule, regenerate it before moving on.

CHARACTER
Name: KAITO. Rarity RARE. Front-line Fighter. Element Wind + Lightning (cyan / white energy).
The attached reference images are the ONLY design source. In every image of a form, keep the same face, eye color, hair shape, hair color, outfit, colors, accessories and weapon. Never invent new clothing. Never mix the forms.
FORM 1 = BASE: young wandering swordsman. Dark navy outfit, purple scarf, black headband with a metal plate, purple sash. Weapon: ONE katana. Ultimate name: "Tempest Edge".
FORM 2 = EVO: same boy, older look. Gold-trimmed long coat, blue scarf. Weapons: TWIN katanas (one in each hand). Ultimate name: "Twin Gale Tempest".
FORM 3 = MAX: sovereign. White-gold armor, gold crown/circlet, feathered cape. Weapon: ONE large lightning "stormblade". Ultimate name: "Heaven-Splitting Storm Edge".

ART STYLE (all images)
- High-detail chibi pixel-art style (about 2.5 heads tall), like a modern mobile pixel RPG.
- Clean, continuous dark outline (1-2px) around the entire silhouette, including hair tips, cape and weapon.
- Hard, crisp edges. No blur, no soft glow, no bloom, no anti-aliased halo around the outline.
- Flat even lighting, lit from the upper left. No colored rim light picked up from the background.

======================================================================
LAYOUT RULES FOR ANIMATION STRIPS (all files whose name ends in _<N>f)
======================================================================
L1. Canvas exactly 1536 x 1024 px, PNG.
L2. Split the canvas into N equal invisible vertical columns (6 frames → 6 columns of 256 px; 4 frames → 4 columns of 384 px).
    Frame k sits centered in column k, from left to right. One pose per column, no more, no fewer.
L3. SAFE AREA: every pixel of a frame (body, hair, cape, weapon) stays at least 16 px inside its own column. Nothing ever crosses a column border. If a pose is too wide, make the character smaller for the WHOLE strip; never let it overlap.
L4. BASELINE: the soles of the feet touch the same horizontal line at y = 720 px in every frame (only airborne frames are higher). The character's body center is at its column's center x.
L5. SCALE: standing height = 300 px (top of hair to soles) in EVERY strip of EVERY form. Same scale in all files.
L6. Character faces RIGHT (toward +x) in every frame.
L7. BACKGROUND: the entire canvas is one flat solid pure green #00FF00 (RGB 0,255,0). No gradient, no floor, no cast shadow, no dust, no speed lines, no light rays, no vignette, no texture.
L8. NO EFFECTS on character strips: no glow, aura, sparks, slash trails, motion blur, afterimages, smoke or lightning. Character and weapon only. (Effects are separate files on black.)
L9. No text, numbers, labels, grid lines, frame borders, watermarks or signatures anywhere.
L10. Loop strips (idle, walk, run): the last frame must flow smoothly back into frame 1.

======================================================================
RULES FOR VFX STRIPS (files with _vfx_)
======================================================================
V1. Canvas 1536 x 1024, 6 frames in 6 columns of 256 px, same as L2/L3.
V2. Background: one flat solid pure BLACK #000000. Effect only, no character, no text.
V3. Bright additive-style energy: cyan #5FF0FF, white #FFFFFF, plus the form's accent (BASE cyan wind, EVO deep blue #2F7BFF wind, MAX pale-yellow lightning #FFF3A0).
V4. The effect is centered in its column; ground effects sit on y = 720.
V5. Frame 1 = small start, middle frames = full size, frame 6 = almost faded out.

======================================================================
RULES FOR SINGLE IMAGES (profile / face / cutin / icons)
======================================================================
S1. Background: flat solid pure green #00FF00 (icons as well).
S2. The subject fits entirely inside the canvas with at least 48 px margin on every side. Never crop the head, hands, weapon tip or cape.
S3. No text, frames, borders, card backgrounds or UI.
S4. Same pixel-art style and outline rules as above.

======================================================================
CHECKLIST: generate EVERY file below (3 forms → replace <form> with base, evo, max)
======================================================================
Folder <form>/anim/  (green, follow L1-L10)
 1  kaito_<form>_idle_6f.png          LOOP breathing stance. 1 neutral, 2 inhale, 3 chest highest, 4 exhale, 5 settle, 6 almost neutral.
 2  kaito_<form>_fidget_6f.png        idle flourish: 1 idle, 2 glance aside, 3 twirl/adjust weapon, 4 hold, 5 return, 6 idle.
 3  kaito_<form>_walk_6f.png          LOOP walk cycle in place: contact, down, pass, up, contact (other leg), pass.
 4  kaito_<form>_run_6f.png           LOOP run cycle in place, body leaning forward, both feet off the ground in frames 2 and 5.
 5  kaito_<form>_attack_6f_hit4.png   basic attack: 1 stance, 2 step in, 3 wind-up (weapon back), 4 SLASH CONNECTS (weapon fully extended forward), 5 follow-through, 6 back to stance.
 6  kaito_<form>_skill2_6f_hit4.png   strong spinning slash: 1 stance, 2 crouch, 3 spin, 4 SPIN SLASH CONNECTS, 5 spin end, 6 stance.
 7  kaito_<form>_ulta_6f.png          ultimate A (charge): 1 stance, 2 raise weapon, 3 power pose, 4 crouch, 5 jump up, 6 top of the jump.
 8  kaito_<form>_ultb_6f_hit2.png     ultimate B (strike): 1 dive down, 2 ULTIMATE STRIKE CONNECTS, 3 impact hold, 4 follow-through, 5 recover, 6 stance.
        BASE: one huge horizontal quick-draw slash. EVO: crossing twin-blade X slash. MAX: stormblade swung straight down from overhead.
 9  kaito_<form>_hit_4f.png           taking damage: 1 flinch, 2 knocked back, 3 stagger, 4 recover.
10  kaito_<form>_dodge_6f.png         back-step dodge: 1 stance, 2 lean back, 3 hop back (airborne), 4 land, 5 crouch, 6 stance.
11  kaito_<form>_guard_4f.png         1 stance, 2 raise weapon to block, 3 block held, 4 lower.
12  kaito_<form>_victory_6f.png       win pose: 1 stance, 2-5 flourish, 6 final heroic pose (held on screen).
13  kaito_<form>_defeat_6f.png        1 hit, 2 knees buckle, 3 kneel, 4 fall, 5 hit the ground, 6 lying flat on the baseline.

Folder <form>/vfx/  (black, follow V1-V5)
14  kaito_<form>_vfx_slash_6f.png     slash arc for the basic attack: spark → full crescent → wisps.
15  kaito_<form>_vfx_burst_6f.png     impact burst for the ultimate: flash → spikes → expanding ring → fade.
16  kaito_<form>_vfx_aura_6f.png      ground aura for the showcase screen: thin ring → swirling wind column → fade (frame 6 flows into frame 1).

Folder <form>/single/  (green, follow S1-S4)
17  kaito_<form>_profile.png          1024 x 1024. Full body, 3/4 view facing right, standing heroic pose, weapon visible, feet near the bottom margin.
18  kaito_<form>_face.png             1024 x 1024. Head and shoulders, front view, calm confident expression, head centered, chin at about 70% height.
19  kaito_<form>_cutin.png            1536 x 1024. Dramatic waist-up action pose for the ultimate banner. Face in the upper third, slightly right of center; weapon swinging across.
20  kaito_<form>_icon_basic.png       1024 x 1024. Basic attack symbol: a single crescent slash.
21  kaito_<form>_icon_skill2.png      1024 x 1024. Skill 2 symbol: a spinning wind blade.
22  kaito_<form>_icon_ult.png         1024 x 1024. Ultimate symbol (BASE wind slash / EVO crossed blades / MAX lightning sword from the sky).

Folder evolve/  (green, follow L1-L10; attach the references of BOTH forms)
23  kaito_base_to_evo_a_6f.png        BASE powers up: 1 stance, 2 clench, 3 crouch, 4 rise, 5 arms out, 6 glowing-white silhouette of the BASE shape.
24  kaito_base_to_evo_b_6f.png        1 white silhouette changing shape, 2-3 EVO outfit appears, 4-5 EVO pose, 6 EVO stance.
25  kaito_evo_to_max_a_6f.png         the same idea, EVO → white silhouette.
26  kaito_evo_to_max_b_6f.png         white silhouette → MAX stance.
(The white silhouette is solid #FFFFFF with a dark outline, not a glow.)

TOTAL: 22 files × 3 forms = 66 files + 4 evolve files = 70 PNG files.

======================================================================
QC: check EVERY file before moving on; regenerate it if anything fails
======================================================================
[ ] exact frame count = the number in the file name, each in its own column
[ ] no pixel touches or crosses a column border; no part of a neighbour frame is visible
[ ] feet on y=720 (except airborne frames), same 300 px standing height as the other strips
[ ] faces right; same outfit, colors and weapon as this form's reference
[ ] background is exactly flat #00FF00 (or #000000 for vfx), with no shadow, floor or gradient
[ ] character strips have no effects or glow; no text anywhere
[ ] hit frame (_hitK) really shows the weapon at full extension / contact

======================================================================
PACKAGING: TWO ZIP FILES
======================================================================
- Never resize, recompress or convert the PNGs. Keep the folder structure.
- KAITO_Part1.zip = MANIFEST.txt + base/anim/ + evo/anim/ + max/anim/          (39 files)
- KAITO_Part2.zip = MANIFEST.txt + base/vfx/ evo/vfx/ max/vfx/ + base/single/ evo/single/ max/single/ + evolve/   (31 files)
- If a zip is larger than 25 MB, split it into KAITO_Part1a.zip, KAITO_Part1b.zip … with the same folders inside.
- MANIFEST.txt lists ALL 70 files (in every zip), one line each:
  path | form | action | frames | hit_frame | background | loop
  base/anim/kaito_base_idle_6f.png | base | idle | 6 | - | green | yes
  base/anim/kaito_base_attack_6f_hit4.png | base | attack | 6 | 4 | green | no
  base/vfx/kaito_base_vfx_slash_6f.png | base | vfx_slash | 6 | - | black | no
  base/single/kaito_base_face.png | base | face | 1 | - | green | no
- At the end, print the checklist with ✓ for each of the 70 files, so missing files are obvious.
```

---

## Where each image is used in the game (so nothing gets missed)

| File | Where it's used |
|---|---|
| idle / fidget | Battle (standing, idle flourish), VIEW page, evolve page |
| walk / run | Running into the stage, VIEW page |
| attack (hit) | Basic attack in battle; damage lands on the hit frame |
| skill2 (hit) | Secondary skill in battle |
| ulta + ultb (hit) | Ultimate in battle (the game joins them into one 12-frame move) |
| hit / dodge / guard / defeat | Taking a hit, MISS, blocking, death in battle |
| victory | VIEW page, win screen |
| vfx_slash / vfx_burst | Effects on the target when an attack / ultimate lands (blended as light) |
| vfx_aura | Behind the character on the VIEW page |
| profile | HEROES profile panel, roster grid, summon / gacha results, index, evolve page, silhouette for unowned characters |
| face | Team slots under EQUIPPED TEAM, battle cards at the bottom, team chips at the top right, team bar |
| cutin | Ultimate banner, DUO skill |
| icon_basic / icon_skill2 / icon_ult | Skill buttons / skill details |
| evolve a+b | Cinematic when evolving BASE→EVO and EVO→MAX |

## Notes for the developer (how the pipeline reads these files)
- Split each strip into N equal columns per the file name, keyed by the `#00FF00` background. The foot anchor is the baseline y=720.
- `_hitK` → `impact = K-1`; damage lands in the middle of that frame.
- `ulta+ultb` → one `skill` (impact = 6 + K-1); `evolve a+b` → `evolve`.
- `vfx/` on black → drawn with `lighter` blending, no chroma key.
- `face` → `pImg()` (team slots / battle cards / chips); `profile` → `heroSpr().url`.

## Revision 2 — one strip at a time + program QC (after ChatGPT said pixel-exact is impossible)

The image generator cannot hit exact pixels (baseline y=720, height 300, 16 px margins).
**That is fine:** `tools/build_kaito.py` re-detects every frame, re-aligns feet/baseline, re-scales and
re-anchors automatically. So L-rule numbers are *targets*, not pass/fail.

**Hard rules (these the pipeline cannot fix):**
1. One file = one animation = ONE horizontal row. Never a combined sheet.
2. Exactly N separate full-body figures, with visible flat green between every pair (≥12 px). Nothing overlapping.
3. Flat pure #00FF00 background. No floor, no shadow, no gradient, no glow bleeding into the green.
4. No VFX, text, numbers, frame borders or labels in anim strips (VFX go in their own files).
5. Same character, same outfit/weapon for the form, same size in every frame, facing right.
6. Nothing touches the image border.

**QC:** run `tools/strip_qc.py` (paste it into ChatGPT's Python tool) on every file before moving on:
`qc('kaito_base_idle_6f.png', 6, strict_feet=True)` for loops (idle/run), `strict_feet=False` for attacks/skills.
Only PASS files go into the zip. Send the first PASS idle strip to the developer early for a pipeline test.
