# CLAUDE.md — handoff guide for AI engineers

KAITO: original premium anime pixel idle RPG. Single-file game `index.html`, Thai UI.

## Read first (in order)
1. `docs/MASTER_SPEC.md` — constraints + status (digest). Verbatim user directives in `docs/spec/01..05` win on conflict.
2. `docs/ROADMAP.md` — what's next.
3. `docs/REPORT.md` — latest audit, UI direction per window, VFX/summon plan, Gemini asset list, test results.
4. `docs/COMBAT_KIT_SPEC.md` — combat engine (ops, statuses, triggers, determinism rules).
5. `docs/CHARACTER_ASSET_SPEC.md`, `docs/ASSET_REQUESTS.md` — art specs and requests.

## Hard rules
- Talk to the user in Thai. Original IP only — no franchise characters.
- Never overwrite `art/kaito/` or `art/rook/` (approved masters). Do not generate character images; request them (`tools/gen_requests.py`).
- Keep hero IDs stable; preserve save data (`localStorage` `psc_save_v1`). Dev/preview tools must not write the save.
- Gameplay must be deterministic w.r.t. visuals: no `Math.random` in visual code (use `VR`), damage via sim-time `evAt`, wave end on `!simBusy()`.
- Do not fake test results. Mark NOT TESTED / BLOCKED.
- Branch `claude/kind-bell-avjlf1`; no PRs unless asked. Commit messages end with the session's attribution lines.

## Tools
```bash
python3 -I tools/build_packs.py --check     # validate art packs + combat kits
python3 -I tools/build_packs.py             # rebuild art/packs.js
python3 -I tools/build_design.py            # rebuild design roster → art/design_roster.js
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
- Windows: `openM(p)` → `rp()` maps page key → `pXxx()` renderer.
- Summon: `summon()` (result + save first) → `playGacha` presentation. Shiny: `shyRate`, `shyTex`.
- Victory: `showVictory`. Preview tool: `openPreview` / `CPV`. Settings: `pSettings` (`fxq`, `rmo`, `cutin`, `skipAnim`).
