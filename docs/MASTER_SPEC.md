# KAITO — Master Specification (consolidated)

This is the structured digest. The user's directives are stored **verbatim** in `docs/spec/` and always win
over this summary if they disagree. Read them in full before large changes.

| File | Content |
|---|---|
| `docs/spec/01_MASTER_SPEC_V4.md` | KAITO Master Specification V4 (sections 1–40): vision, systems, rarities, UI, combat, progression |
| `docs/spec/02_EXTERNAL_ART_PIPELINE.md` | External art production pipeline + character asset pipeline |
| `docs/spec/03_FREEDOM_QUALITY_OVERRIDE.md` | Development freedom & quality override (sections 1–20): rebuild freely, no low-quality shortcuts, vertical slice first |
| `docs/spec/04_UNIQUE_COMBAT_DIRECTIVE.md` | 50 unique characters, mechanics library, rarity visual ladder, timelines, effects quality, preview tool |
| `docs/spec/05_REPORT_REQUEST.md` | The 7-part report request and handoff requirement |

## 1. Product

Original premium anime pixel-art idle auto-battler RPG, Thai UI, PC + phone landscape. Single file `index.html`
(960×540 battle canvas + DOM windows), art packs in `art/<id>/`. Save in `localStorage` key `psc_save_v1`.

## 2. Hard constraints (never break)

1. **Original IP only.** No franchise characters, names, logos or look-alikes.
2. **Roster = Brikk only** (2026-12 directive; Kaito/Rook removed, kept in git history + commit `f5b16c0`). Raw deliveries in `raw/<id>/` are never modified; imported output lives in `art/<id>/`. Claude does not create character images; art comes from the external team (Gemini prompts in `docs/ASSET_REQUESTS.md`).
3. **Character IDs are stable.** Renaming requires a mapping and a save migration.
4. **Save data must be preserved** across updates. Dev tools / previews must not write to the save.
5. **Determinism:** effects quality, FPS, speed, reduced motion and skipping cinematics must not change gameplay results (rules: `docs/COMBAT_KIT_SPEC.md §7`).
6. **Summon results are decided and saved before any animation.** Skip only shortens presentation. Rates and pity shown are the real ones.
7. **No fake data shown as real.** Placeholder art / design-only characters / dev previews are labelled as such.
8. **Honest testing.** PASS only when run and observed; otherwise NOT TESTED / BLOCKED.
9. Thai UI text; communicate with the user in Thai.
10. Git: develop on `claude/kind-bell-avjlf1`, no PRs unless asked, commit trailer lines required (see `CLAUDE.md`).

## 3. Rarity ladder (decision)

| Code | Name | Visual ladder (spec 04) | Summon cinematic (planned length) |
|---|---|---|---|
| R | Rare | clean silhouette, 1 colour accent, simple slashes | 1.5 s |
| E | Epic | element trails, 2 colours, small ring bursts | 2.5 s |
| L | Legendary | gold rim, aura, layered effects | 3.5 s |
| M | Mythic | particles that persist, screen tint on ult | 4.5 s |
| S | Secret | rule-breaking effect (frame break, inversion), unique UI frame | 5.5 s |
| Z | Zero (top tier) | time/space distortion, monochrome + one accent, custom cut-in | 7 s |
| ✦ | Shiny (variant, any tier) | palette variant, sparkle trail, 1/64 | +1 s tell |

Spec V4's Common…Divine names map onto this ladder; a Common tier is intentionally not added (low-value pulls).
Tiers must differ by **shape and motion**, not only colour (spec 03 §7).

## 4. Combat

- Data-driven per-character kits: `docs/COMBAT_KIT_SPEC.md`. Target: 50 characters, each with a unique hook.
- Representatives (one per tier): Kaito R (marks + detonation, wind blade), Mirei E (ricochet + freeze), Seren L (shields, cooldown reduction, buffs),
  Vex M (back-line assassin, bleed, soul stacks, clones, execute), Oboro S (poison, gravity well, fox clone, chain detonate), NULL Z (paradox stacks, time stop, transform).
  Rook R is the tank reference (armor break, quake, shields).
- Effects quality LOW/MED/HIGH/ULTRA (`S.set.fxq`), reduced motion (`S.set.rmo`), skip ult cut-in (`S.set.cutin`), skip summon animation (`S.set.skipAnim`).

- Enemies are always heroes from the roster (V8, `docs/spec/08`); no monster roster. Motion profiles per character/skill (V9, `docs/spec/09`).

## 5. Art pipeline

`docs/spec/02_*`, `docs/CHARACTER_ASSET_SPEC.md`, `docs/ASSET_INTAKE.md`, `docs/ANIMATION_SPEC.md`.
Requests: `tools/gen_requests.py` → `docs/ASSET_REQUESTS.{md,json}`. Intake: drop files into `art/<id>/`, run `python3 -I tools/build_packs.py --check` then `python3 -I tools/build_packs.py`.

## 6. Requirement status (high level)

| Area | Status |
|---|---|
| Battle loop, waves, boss, energy, ult | DONE |
| Unique combat kit engine + statuses + passives | DONE |
| 50 unique characters | 1 / 50 in roster (Brikk benchmark); earlier kits in git history |
| Enemies = heroes (V8 generator, tiers, budget, caps, ult gap, boss phases, Enemy Lab, batch sim) | DONE (`docs/ENEMY_SYSTEM.md`) |
| Motion system V9 (16 styles, per-slot profiles, cinematic lock, Motion Preview) | DONE (`docs/MOTION_SYSTEM.md`) |
| Effects quality + reduced motion + skips | DONE |
| Character Preview Tool | DONE |
| Shiny | DONE (palette shift until shiny art arrives) |
| Victory screen | DONE |
| Defeat screen | TODO |
| Per-tier summon cinematic | PARTIAL |
| Texture VFX player | TODO (waits for art) |
| Ultimate cut-in queue | TODO |
| Save versioning, offline guard | TODO |
| Main Battle Screen rebuilt from UI pack V02 (Visual Master V02) | DONE — WAITING USER VISUAL APPROVAL (`docs/BATTLE_UI_V10.md`) |
| UI redesign of other windows | BLOCKED until battle screen approval (V10/V11) |
| Egg hatching, Boss Rush, Story cut-scenes | TODO |
| Guild / PvP / trade | BLOCKED (no backend) |
