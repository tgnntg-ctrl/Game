# Visual Audit V10/V11 — Main Battle Screen (2026-12-09)

Directives: `docs/spec/10_VISUAL_REBUILD_V10.md`, `docs/spec/11_UI_UX_REDESIGN_V11.md` (verbatim).
Backup: commit `5284b6a` (pushed), local tag `checkpoint/pre-v10`.

## 0. Reference availability — BLOCKED (partial)
- The Reference Pack / gameplay reference images were attached in chat earlier and **are not in the repository**. I cannot open them now.
- Available: written specs `docs/spec/01–09`, Brikk delivery `raw/brikk/` (`art/brikk/master_ref.png`), old evidence screenshots `docs/evidence/`.
- This audit therefore compares the current game against the **written** Master Spec (§4 Main Battle, §5 Art direction + palette, §6 Background, §31–32 UI) and Brikk's art. To compare against the images, re-send them (or commit them to `docs/reference/`).

## 1. Measurements of the current game (real screenshot `mockups/assets/before_battle.png`, 1280×720)
| item | current |
|---|---|
| internal canvas | 960×540, scaled to screen |
| Brikk on screen | ~115 px tall = 16% of height (sprite 1:1 on 960×540; body 89 of 119 px frame; `battleHeight` 29) |
| formation | single line, units at different x on one ground band (no readable 2×2) |
| background | procedural dojo (`bgOf('dojo')`) drawn at **480×270** and upscaled 2× — pixels are twice as big as the character's pixels |
| HUD coverage | top 140 px (title + 4 buttons) + bottom 130 px + left rail 110 px ≈ 45% of screen |
| fonts | Pixelify Sans (254 uses), Silkscreen (134), Press Start 2P — retro arcade |
| icons | 78 emoji / unicode symbols used as icons (★ ⚔ 💎 🎁 🔒 …) |

## 2. Gap analysis
| area | current | target (spec + V10/V11) | gap |
|---|---|---|---|
| Character size | 16% of screen | ~20% (front row), boss 1.3× | +25% scale |
| Proportion / pixel density | BG 2× chunkier than sprites | one pixel grid: BG drawn at 800×450, shown 1.2× with sprites | BG must be re-made |
| Battle composition | one line, enemies cluster near centre stairs | 2×2 per side, diagonal rows, clear centre gap | new formation slots |
| Background quality | procedural shapes, strong central staircase competes with characters | Gemini art, 7 layers, calm centre, parallax | needs BG-LD-01…07 |
| UI density | ~45% of screen is HUD, 4 big buttons over the field | ≤30%, nothing over the field | rebuild HUD |
| Visual hierarchy | all buttons equal weight, bright flat colours | battle first; stage plaque + boss bar second; cards third; menus quiet | rebuild |
| Palette | saturated arcade red/blue/green/yellow buttons | spec palette: #211632 / #111827 / #0B0B14 / gold #D4AF37 #FFE29A / crimson / arcane blue | replace |
| Typography | pixel fonts everywhere | display serif (Cinzel) + Thai sans (IBM Plex Sans Thai); pixel style only in the field | replace |
| Panel design | flat CSS boxes with 2 px borders | ornamental gold frames (UI-FRAME-*) | needs art + rebuild |
| Character cards | flat box, portrait square, bars | portrait in energy ring, ULT state, skill cooldown, rarity identity | rebuild + UI-RAR-* art |
| Animation timing | OK (V9 motion profiles, sim-time) | keep | — |
| Combat feedback | damage numbers in pixel font, small | larger outlined numbers, crit label, hit-stop already present | restyle numbers |
| VFX quality | Brikk VFX sheets correct; some procedural circles | keep sheet VFX, layer order per V10 §08 | verify layers |
| Summon presentation | works, but banner labels Brikk as "SECRET" in showcase | must not mislead rarity | fix in Summon phase |
| Game feel | functional, reads as prototype | premium | whole presentation |

## 3. Visual Master v1 (for approval)
File: `mockups/battle_master.html` (views: Master / Measurements / Before). Uses the real Brikk sprites, VFX and portrait.
- Front-row hero 142 px (19.8%), back row ×0.92, boss ×1.3 with ground aura.
- Formation feet: back row y 478, front row y 580 (1280×720). Player x 200/420 and 300/520; enemies mirrored.
- HUD: top 66 px (level, stage plaque + wave pips, currency), boss bar under the plaque, slim left icon rail, right toasts + DPS, bottom 96 px (4 hero cards with energy ring, speed 1×/2×/3×, AUTO, AUTO ULT, Summon medallion).
- **Placeholders, not final:** the background is the old procedural dojo; frames, buttons and icons are CSS/SVG drafts. Their final art is requested in `docs/GEMINI_REQUESTS_V10.md`.

## 4. Architecture review (§13)
`index.html` is 679 KB / 4038 lines with every system inside. Recommendation after the Visual Master is approved:
split into ES modules under `src/` (core, combat, enemy, motion, vfx, cinematic, assets, ui, audio, save, dev) with a tiny build step that inlines them back into one `index.html` for delivery (the artifact needs one page). Game logic moves first without changes (determinism test `tdet.js` must stay `SAME true`), then the renderer/UI is rewritten module by module. Not started — this is a large change and waits for approval of the battle look.

## 5. Next steps (blocked on approval)
1. Approve or correct Visual Master v1 (scale, formation, HUD layout, palette, fonts).
2. Gemini delivers BG-LD-01…07 and the UI kit → import.
3. Rebuild battle renderer + HUD in the game to match the approved master; compare screenshot vs master.
4. Only then expand to Hero Inventory, Character Details, Summon, …
