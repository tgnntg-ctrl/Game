# Character ZIP import pipeline (benchmark: 001 Brikk)

One command turns a delivered character ZIP into a game-ready pack:

```bash
python3 -I tools/import_character.py <delivery.zip> --id brikk [--height 88] [--element ice] [--role tank] [--force]
python3 -I tools/build_packs.py            # validate + rebuild art/packs.js
```

The ZIP must contain `ASSET_MANIFEST.json` (filename, role, frames, dims, duration, anchor per asset) and `CHARACTER_SPEC.json` (name, rarity, palette, combat_kit).

## Steps (what the tool does)

| # | step | rule |
|---|---|---|
| 1 | copy ZIP + extract into `raw/<id>/` | raw is never written again (extracted images are git-ignored; the ZIP is committed) |
| 2 | verify every manifest entry | bytes, sha256 prefix, PNG dims, frame count = width / cell; FAIL stops the import |
| 3 | sprite sheets (green `#00FF00`) | hard key: border flood fill + enclosed pockets judged by colour stats; palette rule (spec has no green → any green pocket is background); 1-px despill ring |
| 4 | frame split | equal fractional cells (e.g. 1493 px / 8), isolation check: a component crossing a cell edge = reject (no bleed from neighbour frames) |
| 5 | scale + pivot | one density for all sheets: `D = target_height / idle frame-0 body height`; per-sheet correction when a sheet was drawn at a different size (Brikk attack ×0.905); area (box) downscale on premultiplied RGBA, then hard alpha; pivot = feet centre of frame 0 |
| 6 | combat VFX (green) | soft key by greenness + despill, `blend: normal` (additive blew out to white on light floors) |
| 7 | status VFX on black (barrier) | brightness → alpha, `blend: add`, loop, anchor CENTER, height = 1.3 × character |
| 8 | portrait | linear filter (UI art): profile 300×400, face 144, cut-in, summon art |
| 9 | `forms.json` + `pack.json` | anims idle/attack/skill/ult only (V7), `vfx` meta (fps, blend, anchor), `vfxUse`; keeps hand-written `combat`, `motion`, `forms`, `special`, `passive` |
| 10 | technical QC | integrity, dims, empty/duplicate frames, residue, transparent noise, edge spill, halo, clipped, cross-frame, fragments, pivot drift, scale stability, `green_hue_residue` |
| 11 | status registry | `assets_status/<id>.json`; REJECTED is never auto-approved |

Gameplay sprites draw nearest-neighbour (`imageSmoothingEnabled=false`, integer positions).

## Brikk result (2026-12-09)

- 10 / 10 images PASS integrity; QC totals: PASS 124, WARN 1 (ult VFX frame 4 touches its cell edge — content, not bleed), FAIL 0.
- `green_hue_residue` PASS on every strip (detector verified: one injected green pixel → FAIL).
- Measured: attack sheet drawn ~10 % larger than idle → corrected; VFX sheets 1493 px wide → fractional cells, isolation PASS.

## Combat wiring (pack.json `combat`)

| slot | timeline |
|---|---|
| basic *Crystal Hammer Smash* | tank `hop` motion (antic .12 → hop .17 → impact .15 → return .2); single front hit + armor-break; sprite VFX `hit` peaks on the damage frame |
| skill *Crystal Fortress* | self shield + guard +15 % 5 s + Temper stack; 3 crystal shards erupt in a line (`vfx on:line`), piercing hit + 0.3 s stun |
| ult *Crystal Bastion* | front AoE (r 170) + 0.5 s stun, crystal pillars on each foe (`vfx on:foes`), team shield 0.18 s later; ×3 tiers |
| passive *Bastion Temper* | on hurt (30 %, cd 1.5 s) +1 Temper (max 5): −3 % damage taken and +6 % shield strength per stack; below 40 % HP once per wave: shield 18 % max HP |
| barrier | any shield > 0 draws the additive crystal barrier loop over the unit (alpha .5, flashes when it absorbs) |

New kit ops: `vfx` (data-driven sprite VFX layer: `k`, `on` target/self/foes/line, `sc`, `rot`, `a`, `blend`, `ly`, `dx`, `dy`, `n`, `gap`), `sfx`, `buff k:"guard"`, `hit pierce`.
VFX `at` may be `impact-0.2` so the VFX peak frame lands on the damage event.

## Checklist for character 002+

1. Run the import; read `art/<id>/import_report.json` (FAIL = stop, WARN = look at the visual QC sheet).
2. Write `combat` + `motion` in `art/<id>/pack.json` (re-import keeps them).
3. `python3 -I tools/build_packs.py --check`.
4. Copy `tests/tbrikk.js`, change the id, run it; check screenshots for rectangles, green/black edges, stretched frames.
5. `node tests/tdet.js` must print `SAME true`.
