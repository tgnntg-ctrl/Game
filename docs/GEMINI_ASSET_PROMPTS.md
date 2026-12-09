# Gemini prompt pack: 5 images per character

The image set is cut down from 70 images to **5 images per character** (3 forms). Developer (Claude) cuts the sheets into frames,
re-aligns feet, re-scales, removes the green, and cleans edges. Anything the game can generate in code
(VFX, evolution scenes, hit/dodge/fall reactions, icons) is not drawn.

| # | Image | Ratio / size | Contents | Used in game |
|---|---|---|---|---|
| 1 | MODEL SHEET | 16:9, 4K | 3 forms side by side, full body, front 3/4 view | Profile, roster, gacha, face in team slots (I crop the face), evolve page, reference for images 2-5 |
| 2 | BATTLE SHEET – BASE | 16:9, 4K | 5 rows × 6 frames | All battle animations for BASE |
| 3 | BATTLE SHEET – EVO | 16:9, 4K | 5 rows × 6 frames | All battle animations for EVO |
| 4 | BATTLE SHEET – MAX | 16:9, 4K | 5 rows × 6 frames | All battle animations for MAX |
| 5 | CUT-IN SHEET | 21:9 (or 16:9), 4K | 3 dramatic waist-up panels, one per form | Ultimate banner, DUO skill |

**What I make in code (don't draw these):** slash/burst/aura VFX, the evolution cinematic, hit flinch (flash + knockback),
dodge (back-hop + afterimage), defeat (fall + fade), victory (jump + sparkles), skill icons.

**If Gemini is not the Pro model / can't output 4K:** split each battle sheet into 2 images (rows 1-3 and rows 4-5),
which makes 8 images total. Do not add more figures to one image than this: more figures = smaller = broken anatomy.

---

## Step 0: Setup message (send once at the start of a new Gemini chat, with the character's reference images attached)

```text
You will draw game sprite sheets for one character, one image per message. I will send a separate
request for each image. Read these rules once and apply them to EVERY image in this chat.

CHARACTER: KAITO — wandering swordsman, Wind + Lightning element (cyan/white energy).
FORM BASE: young swordsman, dark navy outfit, purple scarf, black headband with a metal plate,
  purple sash. Weapon: exactly ONE katana.
FORM EVO: same boy, slightly older, gold-trimmed long navy coat, blue scarf.
  Weapons: exactly TWO katanas, one in each hand.
FORM MAX: sovereign, white-gold armor, gold circlet, feathered cape.
  Weapon: exactly ONE large lightning "stormblade".
The attached images are the design source. Keep the same face, eye color, hair shape and color,
outfit, colors and weapon for a form in every image.

STYLE: high-detail chibi pixel art, like a modern mobile pixel RPG. Clean dark outline around the
whole silhouette. Flat even light from the upper left. Crisp edges.

ANATOMY (most important — check every figure):
- Proportions: about 2.5 heads tall. Head : body = 1 : 1.5.
- Exactly 2 arms, 2 legs, 1 head per figure. Both legs the same length; both arms the same length.
- Relaxed arm length: fingertips reach the middle of the thigh. Arms never stretch longer, even in attacks;
  reach comes from stepping and leaning, not from longer arms.
- Elbows and knees bend the natural way. Shoulders stay level with the body.
- Hands are small closed chibi fists or clear grips around the weapon handle. The weapon touches the hand.
- The body is one clean shape: cape, scarf and hair are attached to the body, with no loose blobs,
  extra limbs, growths or duplicated parts.
- Weapon count per form is fixed (BASE 1, EVO 2, MAX 1) in every frame.
- Same size in every frame of a sheet. Standing frames all have the same height.

SHEET LAYOUT (battle sheets):
- Background: one flat solid pure green #00FF00 over the whole image. Plain green only: the ground is
  invisible, characters stand on nothing, with no shadow under the feet.
- Figures are arranged in a clean grid: rows from top to bottom, frames from left to right.
- Each figure sits alone in the center of its cell with a wide band of plain green around it.
  Figures never touch or overlap each other, and weapons stay inside their own cell.
- All figures face RIGHT.
- Character only: plain green around the character, with no effects, glow, trails, speed lines,
  sparks, dust, text, numbers, labels, grid lines or borders.
- Keep a wide empty green margin around the whole image, especially the bottom-right corner.

Reply "ready" and wait for my first request.
```

---

## Image 1: MODEL SHEET (send after "ready")

```text
Image 1 of 5 — MODEL SHEET, 16:9, highest resolution.
Three full-body figures side by side on plain flat #00FF00 green, evenly spaced with wide green gaps:
left = BASE, center = EVO, right = MAX. Each in a confident standing pose, 3/4 view facing right,
weapon(s) held visibly, feet near the bottom, full head-to-toe with green margin all around.
All three the same height and scale. Face clearly visible, calm confident expression.
Character only on plain green; no text, shadow, effects or borders.
```

**Check before going on:** correct weapon count per form, no extra limbs, normal arm length. This image
is the reference for all the following images, so if it isn't right, redo it until it is.

---

## Image 2-4: BATTLE SHEET (send one per form, attaching image 1)

Replace `<FORM>` with BASE, then EVO, then MAX. Replace `<ULT>` with the line for that form.

```text
Image <n> of 5 — BATTLE SHEET for FORM <FORM> only. Use the <FORM> figure in the attached model sheet
as the exact design. 16:9, highest resolution. Plain flat #00FF00 green.
A clean grid of 5 rows × 6 columns = 30 figures, all facing right, same scale, each alone in its cell.

ROW 1 — IDLE (loops): 1 neutral stance, 2 inhale, 3 chest highest, 4 exhale, 5 settle, 6 almost neutral.
  Very small changes between frames; feet stay planted.
ROW 2 — RUN (loops, in place): body leaning forward, legs in a run cycle, both feet off the ground
  in frames 2 and 5; frame 6 flows back into frame 1.
ROW 3 — BASIC ATTACK: 1 stance, 2 step forward, 3 wind-up with weapon back,
  4 CONTACT: weapon fully extended forward, 5 follow-through, 6 back to stance.
ROW 4 — SKILL: 1 stance, 2 crouch, 3 spin, 4 CONTACT: spinning slash at full swing, 5 spin ends, 6 stance.
ROW 5 — ULTIMATE: 1 power stance, 2 raise weapon high, 3 crouch to jump, 4 airborne above,
  5 CONTACT: <ULT>, 6 landing pose.

Anatomy check for every figure: 2 arms, 2 legs, normal arm length (reach comes from leaning and
stepping), correct weapon count, nothing detached. Character only: no effects, trails or glow.
```

`<ULT>`:
- BASE: `one huge horizontal quick-draw slash, katana extended level`
- EVO: `crossing twin-blade X slash, both katanas crossed in front`
- MAX: `stormblade swung straight down from overhead`

---

## Image 5: CUT-IN SHEET (attach image 1)

```text
Image 5 of 5 — CUT-IN SHEET, 21:9 (or 16:9), highest resolution. Plain flat #00FF00 green.
Three dramatic waist-up action portraits side by side with wide green gaps between them:
left = BASE, center = EVO, right = MAX. Each one: face in the upper third, intense eyes,
weapon swinging across the body toward the right, scarf/cape blowing. Same designs as the model sheet.
Characters only on plain green; no effects, text, frames or borders.
```

---

## When Gemini gets something wrong (fix only that part, don't redo the whole image)

Gemini can edit an image it has already made. Use an edit prompt such as:

```text
Edit the last image: redraw only ROW 3, FRAME 4. The arm is too long — make it normal length
(fingertips at mid-thigh when relaxed) and get the reach by leaning the body forward. Keep everything else
exactly the same.
```

```text
Edit the last image: in ROW 5 the figures touch each other. Make the figures in that row slightly
smaller so there is plain green between every figure. Keep everything else the same.
```

```text
Edit the last image: remove the shadow / glow / speed lines and make the whole background plain
flat #00FF00.
```

Common problems to look for and fix with an edit:
- Arm or leg too long, an extra hand, a third leg, or a growth sticking out of the body
- Wrong weapon count (EVO must have 2, BASE/MAX 1)
- Outfit or hair color changes between frames
- Figures touching or overlapping
- Glow, shadow, or a floor drawn in

## Sending the images

Just save the 5 PNGs (best quality, no cropping/resizing) with these names, and send them in one zip
(5 images at 4K is usually 15-30 MB; if it's too big, send 2 zips: images 1-2 and 3-5):

```
kaito_1_model.png
kaito_2_battle_base.png
kaito_3_battle_evo.png
kaito_4_battle_max.png
kaito_5_cutin.png
```

---

## Notes for the developer
- Slicing: detect rows by horizontal green bands, then frames by column projection within each row;
  drop blobs < 0.5% of the cell area (the Gemini watermark sparkle in the corner, stray pixels).
- Rows → anims: idle(r1, loop), run(r2, loop), attack(r3, impact 3), skill2(r4, impact 3), skill(r5, impact 4).
- Feet: per-frame foot anchor = lowest opaque row; normalize standing height across rows from the idle row.
- Model sheet → profile per form (crop each figure), face per form (crop head + shoulders from the same figure).
- Cut-in sheet → 3 panels by column projection.
- Code-made: VFX, evolve, hit/dodge/defeat/victory (from idle/attack frames + tweens), icons.
