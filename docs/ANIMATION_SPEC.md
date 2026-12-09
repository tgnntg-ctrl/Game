# Character & Animation Specification — Pixel Spirit Clash

**Style:** 2D Chibi Pixel Art, side view.

- **Proportions:** about 2.5 heads.
- **Outline:** dark (#140c1e) around the character and weapon.
- **Shading:** 2–3 tones per base color.
- **VFX:** pixel effects in a layer separate from the character.

![Animation sheet](anim_sheet.png)

> Sprites are currently drawn by code (`build()` = front pose, `rig3()` = battle frames). Each frame has its own index (below), so a hand-drawn PNG sprite sheet can replace them one frame at a time.

## Frame size and anchor point

| Item | Value |
|---|---|
| Battle frame | 64×60 px (66×62 with outline) |
| Front View frame | 48×56 px (50×58 with outline) |
| Hip anchor | x = 28, feet at y ≈ 61 (outlined coordinates) |
| Facing | Right; flipped horizontally for enemies |
| Display scale | 1 sprite px = 0.52 × unit scale |

Battle frame indices: `idle 0–7 · fidget 8–13 · attack 14–20 · skill 21–30 · hurt 31`

---

## 1. Front / View Pose (character page, cards, Index, summon)

- **Camera:** 3/4 front, turned slightly right. The whole body is visible, standing at full height.
- **Pose:** relaxed and confident. The weapon arm holds the weapon at the side (blade pointing up / staff upright / bow upright), the other arm hangs naturally.
- **Show clearly:** face, eyes with highlights, hairstyle and bangs, the full outfit (collar, belt, robe, cape), and form accessories (halo / crown / horns / wings / mask / face marks).
- **Frames:** 1 main frame plus a breathing frame (body down 1 px).
- **Difference between forms (Normal → Evolved → Awakened):** outfit and hair colors change, accessories are added, plus a glow aura in battle.

## 2. Idle & Fidget (waiting in battle)

### Idle Loop — 8 frames (8 fps)
Breathing curve b = (1 − cos t)/2, t = frame/8 × 2π

| Frame | Hip | Legs | Arms / weapon | Hair / cape |
|---|---|---|---|---|
| 0 | baseline | ready stance, front knee forward | guard pose | still |
| 1–3 | down 1 px | knee bends +2–4° | arm sways +3°, weapon +4° | swings forward |
| 4 | lowest point | most bent | back to center | at the end of the swing |
| 5 | rising | | arm sways −3° | swings back |
| 6 | rising | | | **blink** (eyes closed) |
| 7 | baseline | | | loop seam |

### Fidget — 6 frames (triggers randomly every 4–8 seconds, lasts 0.75 s)

| Weapon type | Frames 0–1 | Frames 2–3 (peak) | Frames 4–5 |
|---|---|---|---|
| Blade (katana/sword/scythe/club) | raise the weapon over the shoulder | rest it on the shoulder, head dips 1 px, **close eyes** | lower it back into guard |
| Fist | bring both fists to the chest | bump fists, head lifts | back to guard |
| Caster (staff/book) | lift the staff | **spin the staff a full turn** | back to the side |
| Ranged (bow/gun) | raise the weapon to look at it | hold it up | lower it back to aim |

## 3. Basic Attack — 7 frames (0.42 s)

| Frame | Phase | Description (blade) | VFX layer |
|---|---|---|---|
| 0–1 | **Anticipation** | crouch 2–3 px, lean back, swing the weapon back over the head (215–245°), eyes narrow, teeth clench | — |
| 2–3 | **Strike (peak)** | lunge forward +4–6 px, lean forward, stride out, the weapon sweeps from overhead down to the front | **element-colored crescent arc** + white edge |
| 4–6 | **Recovery** | hold the weapon low in front briefly, then step back into guard | fades out |

- **Fist:** pull the fist back, then a straight punch with the arm fully extended, plus the arc.
- **Gun:** raise and aim, fire (muzzle flash on frame 2), recoil on frame 3, then lower.
- **Bow:** draw the string to the face, release on frame 3, then lower.
- **Caster:** raise the staff, thrust it forward with the orb glowing, then pull back.

## 4. Skill Attack — 10 frames (1.0 s)

| Frame | Phase | Description | VFX layer |
|---|---|---|---|
| 0–2 | **Charge** | rise off the ground 1→3 px, raise both arms / hold the weapon overhead, feet together, eyes closed in concentration, hand glows | **ring of energy dots converging on the body** (radius shrinks each frame) + glowing core + rotating magic circle on the ground |
| 3–5 | **Burst (peak)** | lunge forward +5 px, lean 6, front arm fully extended, the weapon sweeps from 200° → 60° (blade) / points forward (caster), wide stride | **large shockwave crescent** + white edge, then the character's own signature skill effect (dash, spiral, black flame, domain, fox, petals…) + cut-in banner |
| 6–7 | **Follow-through** | hold the pose with the weapon low in front, serious face, cape still swept back | aura fades |
| 8–9 | **Return** | step back into the Idle stance | — |

**How it differs from a basic attack:** it floats and charges first, the frames are longer (10 vs 7), and it has 3 effect layers (charge ring, shockwave, signature skill) plus a cut-in and slow-motion.

## 5. Hurt

1 frame: lean back 4, step back 2 px, arms fling back, eyes squeezed shut (> <), mouth open, plus a white flash. Also used when stunned. Death = the hurt frame, fading out.

## 6. Signature skills of each new character

| Character | Skill | VFX |
|---|---|---|
| Kenji | Raikō: Heaven Splitting Flash | dashes through the enemy line as lightning → cross-slash marks |
| Haruto | Grand Spiral Tempest | a sphere of wind spinning in 3 layers grows in the hand → flies out and explodes in rings |
| Sayo | Kokuen: Black Sun Pyre | black-purple flames erupt over every enemy |
| Rei | Domain: Endless Horizon | a full-screen starry space domain, enemies freeze, then explode |
| Akari | Nine-Tail Spirit Rampage | a giant fire fox head charges through the enemy line |
| Sakuya | Thousand Petal Waltz | petal blades whirl around every enemy |
