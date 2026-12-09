# Audit and status against MASTER_PROMPT (2026-12-09)

> **Summary:** this is **not finished, commercial-quality work**. The 4-hero vertical slice runs, and its systems work. But every sprite is drawn by code (procedural). None is a hand-made production asset, so the visuals can't fully reach the level of the 8 references. Missing assets are listed in section 4.

## 1. Project structure (audit)
- One file, `index.html` (~440 KB): HTML/CSS/JS on a 960×540 canvas, with no build step.
- No image or audio files. Sprites, icons, backgrounds and VFX are all drawn with code. Music and sound effects are synthesized with WebAudio.
- Systems that already worked and were kept: stages/waves/bosses, tower, raid, gacha, items, traits, potential, evolution (3 forms), save/backup, story, settings.
- 24 heroes. **All 24 now use Rig v2**, with poses grouped by weapon type: katana/sword, fist, staff, scythe, club, bow, gun, book.

## 2. What was done in this phase (P1 vertical slice)
| Item | Details |
|---|---|
| Rig v2 | IK arms and legs, 4-tone hue-shifted shading, selective outline, fixed back-foot anchor (no foot sliding) |
| Animation | idle 4 frames + attack 4 frames (wind-up → slash/strike → follow-through → recover) with smear arcs in the element color |
| 9 weapon types | katana, sword (crossguard), gauntlets, staff, scythe, club (mace), bow (draw, nock, release), gun (aim, muzzle flash, recoil), book (open pages, cast circle). New hairstyles bob and mohawk |
| Hit / death | Hit = recoil tilt + white flash; death = fall backward pivoting at the feet + fade (transforms, not dedicated frames) |
| Enemies | Rig v2 for every humanoid enemy and boss; new slimes with shading and squash/stretch |
| Cut-in | The hero cut-in crop moved onto the face (rig v2); the boss shows full body instead of a cropped section |
| Evolution forms | Normal / Evolved / Awakened differ in costume color, hair, accessories (horns, crown, mask, wings, halo) and weapon glow tiers. In battle, Evolved adds an aura and motes; Awakened adds an outline glow and a rotating sigil ring |
| Cinematic queue | `qB()` queues banners so they don't overlap, skips duplicates, and pauses while a cut-in is showing |
| Compact UI | The side menu is now a translucent 2-column icon panel (labels on hover) and collapses to a single ☰ button, with a red dot if anything needs attention; the setting is remembered. Hero cards are slimmer (84→58 px) and translucent — `menu_compact.png`, `menu_collapsed.png` |
| VIEW page | New front-facing sprite (64×84) per hero and form: breathing, blinking, hair/cape sway; tap the character to make them raise their weapon with a sparkle burst — `page_view.png`, `view_front_idle_pose.gif` |
| Animated portraits | The hero, evolve and star pages and the enchant card all play the idle animation (7 fps); tap a portrait to play the attack. Team page Lv bar text no longer overlaps |
| Accessibility | "Reduce flashing" setting plus the existing screen-shake toggle and `prefers-reduced-motion` support |
| Performance | Headless Chromium (software render): average **60.2 FPS**, p95 frame time **16.7 ms** during battle. This is a headless test, not a real phone |

## 3. Acceptance checklist
| Criterion | Result | Evidence |
|---|---|---|
| Battle with 4 heroes running, no JS errors | PASS | `evidence/battle_mixed_forms.png`, chk.js = no errors |
| At least one normal/evolved pair visibly different | PASS | Rin EVO vs Kaito normal in `battle_mixed_forms.png` |
| Detailed arena (background + ambient + torches) | PASS (procedural) | same image |
| Enemy wave + boss | PASS (mechanically) | `ultimate_cutin.png` |
| Bosses and enemies on the same rig as heroes | PASS (procedural) | All 5 bosses + raid boss + 15 enemy types use rig v2. Bosses have a heavier build, spiked pauldrons, large horns and glowing eyes. Slimes are redrawn with 4-tone shading, gloss and 8 squash/stretch frames — `boss_cutin.png`, `battle_enemies.png` |
| Boss art at reference level | **BLOCKED** | Still code-drawn; needs a hand-drawn boss sprite sheet |
| Ultimate cut-in + banners that don't overlap | PASS | `ultimate_cutin.png` → `skill_vfx.png` (banner waits until the cut-in ends) |
| Distinct signature VFX per hero | PARTIAL | There are many VFX types (beam/nova/eclipse/meteor…), but they aren't designed specifically for each of the 4 heroes |
| hit / death animations | PARTIAL | Uses transforms (recoil, fall-down), not dedicated frames |
| victory animation | **FAIL** | None yet |
| All 24 heroes at the same standard | PASS (procedural) | `battle_new_rigs.png`, `hero_cutin.png` |
| Art quality near references 1–8 | **BLOCKED** | Needs hand-made assets (section 4) |

## 4. Assets needed to reach the references (not yet available)
**Character sprites** (PNG sprite sheets, transparent background, nearest-neighbor, frame size ~96×64 or 128×96, consistent foot anchor):
- Per hero × 3 forms: idle 6–8f, run 6f, attack 6–8f, skill cast 6f, ultimate 10–14f, hit 2–3f, death 6f, victory 6f.
- Start with the 4 slice heroes (Kaito/Rin/Aria/Kuro), then the remaining 20.

**Other assets:**
- **Boss and enemies:** at least 3 bosses (idle/attack/skill/hit/death), 6–8 normal enemy types.
- **Portraits:** bust/cut-in art for each hero and form (for the ultimate cut-in and hero tab), ~256×256 pixel art.
- **VFX sheets:** slashes, impacts, an element ring per element, projectiles, ultimate effects (8–16 frames, additive-ready).
- **Backgrounds:** at least 3 arenas with parallax layers (sky/far/mid/ground/foreground props).
- **UI kit:** 9-slice frames, buttons in each state, menu icons, a game font licensed for Thai and English.
- **Audio:** BGM and SFX (licensed).
- **Licensing:** every file must be original art or come with written proof of commercial-use rights.

**Brief for a pixel artist:** use the references for style only (chibi-action proportions, 2–4 shade levels per material, dark selective outlines, strong silhouettes, Awakened = new costume, weapon and aura). Don't copy reference characters or the Roblox overlay. Use `asset-manifest.json` as the frame list. The code is ready to swap sprite-sheet files in for `rig2()` per character.

## 5. Asset manifest
See `docs/asset-manifest.json`. It has 149 entries (character × form × action), each with frame size, frame count, fps, anchor, source, license and status. Every entry is marked `production_asset: MISSING`.
