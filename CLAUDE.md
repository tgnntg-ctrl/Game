# CLAUDE.md — handoff guide for AI engineers

KAITO: original premium anime pixel idle RPG. Single-file game `index.html`, Thai UI.

## Read first (in order)
1. `docs/MASTER_SPEC.md` — constraints + status (digest). Verbatim user directives in `docs/spec/01..05` win on conflict.
2. `docs/ROADMAP.md` — what's next.
3. `docs/ASSET_PIPELINE.md` — character ZIP import (Brikk benchmark).
4. `docs/ENEMY_SYSTEM.md`, `docs/MOTION_SYSTEM.md` — V8 enemies + V9 motion.
5. `docs/REPORT.md` — latest audit, UI direction per window, VFX/summon plan, Gemini asset list, test results.
5. `docs/COMBAT_KIT_SPEC.md` — combat engine (ops, statuses, triggers, determinism rules).
6. `docs/CHARACTER_ASSET_SPEC.md`, `docs/ASSET_REQUESTS.md` — art specs and requests.

## Current phase (V10/V11, 2026-12)
Feature work is STOPPED. Visual rebuild, battle screen first. The approved target is **Visual Master V02** (`docs/reference/visual_master_v02.png`) from the PIXEL SPIRIT CLASH Main Battle UI pack.
Battle screen is rebuilt from that pack: `docs/BATTLE_UI_V10.md` (what/where/gaps), assets `art/ui/battle/` (import + repair: `tools/import_ui_pack.py`, QC `docs/UI_PACK_QC.md`), test `tests/tbattle_v10.js`.
`mockups/battle_master.html` (my v1 draft) and `docs/GEMINI_REQUESTS_V10.md` are superseded by the delivered pack. Summon (Screen 002) is rebuilt in the new modern navy/cyan/orange/purple style (Global UI Design System V2.0, kit `KU`). Other windows wait for their approved masters/asset packs.

## Hard rules
- Talk to the user in Thai. Original IP only — no franchise characters.
- Roster is **Brikk only** (user directive, 2026-12): `art/kaito`, `art/rook` and the design roster were removed; they live in git history and commit `f5b16c0`. Brikk (`art/brikk/`) is the production benchmark for the next 49 characters.
- Never modify `raw/<id>/` (original deliveries). Do not generate character images; import delivered ZIPs with `tools/import_character.py`.
- Keep hero IDs stable; preserve save data (`localStorage` `psc_save_v1`). Dev/preview tools must not write the save.
- Gameplay must be deterministic w.r.t. visuals: no `Math.random` in visual code (use `VR`), damage via sim-time `evAt`, wave end on `!simBusy()`.
- Do not fake test results. Mark NOT TESTED / BLOCKED.
- Branch `claude/kind-bell-avjlf1`; no PRs unless asked. Commit messages end with the session's attribution lines.

## Tools
```bash
python3 -I tools/build_packs.py --check     # validate art packs + combat kits
python3 -I tools/build_packs.py             # rebuild art/packs.js
python3 -I tools/import_character.py <zip> --id <id> [--element ice --role tank] [--force]   # import a character ZIP
python3 -I tools/gen_requests.py            # rebuild docs/ASSET_REQUESTS.{md,json}
```

## Run & test
```bash
cd /home/user/Game && (setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 &)
```
Open `http://localhost:8765/index.html#dev` → dev panel (`DEV` global, reveal previews, CHARACTER PREVIEW).
Tests: `tests/README.md` (Playwright, headless Chromium preinstalled; do not run `playwright install`).

## Code map (index.html)
- Data: `HEROES`, `HIDS`, packs from `art/packs.js` (`HEROES[id].pack`, `.combat`).
- Battle: `newB`, `startStage`, `update(dt)`, `unitTick`, `basic`, `castSkill`, `hit`, `kill`, `stageClear`, `render`.
- Combat Kit Engine: search `Combat Kit Engine` (`KOPS`, `runKit`, `kitOn`, `kTarget`, `addStatus`, `evAt`, `cevTick`, `simBusy`).
- Enemies (V8, `docs/ENEMY_SYSTEM.md`): `genEnemyTeam`, `mkFoeHero`, `placeFoes`, `ETIER`, `phaseTick`, `eUltOk`, Enemy Lab `openELab`, `simBattle`, `eBatch`. No monster roster: enemies are heroes.
- Motion (V9, `docs/MOTION_SYSTEM.md`): `MSTYLES`, `motOf`, `motionDash`, `motionImpact`, `dashTick`, `cineOk`; profiles in `pack.motion`.
- Windows: `openM(p)` → `rp()` maps page key → `pXxx()` renderer.
- Summon: `summon()` (result + save first) → `playGacha` presentation. Shiny: `shyRate`, `shyTex`.
- Summon (V2 UI kit, `docs/SUMMON_UI_V2.md`): `KU` components, `pSummonK`, banners `BAN`, history `S.sumH`; assets `art/ui/s2/` (`tools/import_summon_v3.py`); test `tests/tsummon_v2.js`; legacy window via `?oldsum`.
- V10 battle HUD: CSS block `V10 Main Battle HUD`, `#game.v10`; canvas `v10Bg`, `v10Bars`, `uiBurst`, `bossHud`; asset loader `UIP(key)` (keys from `art/ui/battle/uipack.js`); formation `HPOS/EPOS/EPOSB`; scale `USCALE`.
- Victory: `showVictory`. Preview tool: `openPreview` / `CPV`. Settings: `pSettings` (`fxq`, `rmo`, `cutin`, `skipAnim`).
