# KAITO — Development Roadmap

Status keys: DONE · IN PROGRESS · TODO · WAITING ART · BLOCKED. Update this file when you finish an item.

## A0. V10/V11 Visual rebuild (current)

| step | status |
|---|---|
| backup (`5284b6a`, tag `checkpoint/pre-v10`) | DONE |
| audit + gap analysis (`docs/VISUAL_AUDIT_V10.md`) | DONE (reference images missing from repo) |
| Main Battle Visual Master v1 (`mockups/battle_master.html`) | SUPERSEDED by delivered Visual Master V02 |
| UI pack import + repair (`tools/import_ui_pack.py`, `docs/UI_PACK_QC.md`) | DONE |
| battle screen rebuilt to Visual Master V02 (`docs/BATTLE_UI_V10.md`) | DONE — WAITING APPROVAL |
| Summon window (Screen 002) in new UI kit V2 (`docs/SUMMON_UI_V2.md`) | DONE — WAITING APPROVAL (master image missing) |
| Gemini requests BG-LD + UI kit (`docs/GEMINI_REQUESTS_V10.md`) | WAITING ART |
| other windows | BLOCKED until battle approved |

## A. Phases

| Phase | Goal | Items | Status |
|---|---|---|---|
| P0 | Foundations | pack pipeline, validator, approved masters imported, dev panel, tests in `tests/` | DONE |
| P1 | Vertical slice look | shiny; victory screen; reveal beams; combat kit engine; effects quality; preview tool | DONE |
| P1 | Vertical slice art | parallax dojo, 9-slice UI, rarity frames, VFX sheets, summon art, boss (`docs/ASSET_REQUESTS.md` P1) | WAITING ART |
| P2 | Hero-vs-hero enemies + motion | V8 enemy generator, boss variants, Enemy Lab, batch sim; V9 motion profiles + preview (`docs/ENEMY_SYSTEM.md`, `docs/MOTION_SYSTEM.md`) | DONE |
| P2 | Combat feel | ult cut-in queue; typed damage numbers + cap; boss telegraphs; texture VFX player w/ fallback | TODO |
| P2 | Data safety | save `ver` + migrations; offline clock guard | TODO |
| P3 | Summon | per-tier cinematic timeline (R…Z + shiny, `docs/REPORT.md §5`); history; reveal replay in Collection | PARTIAL |
| P4 | Heroes UX | details Kit tab with mini-preview; team presets; compare; favourites; formation drag-swap | TODO |
| P5 | Progression windows | jackpot presentation for traits; potential star map; evolution in-window cinematic; defeat window | TODO |
| P6 | Content | worlds 2–6 parallax; story cut-scenes; boss rush; egg hatching; tower presentation | TODO / WAITING ART |
| P7 | Audio & settings | mixer channels; settings restructure (Graphics / Cinematics / Audio) | TODO |
| P8 | Online | guild, PvP, trade | BLOCKED (backend) |

## B. Next 5 tasks for the next engineer (in order)

0. Import character 002 with `tools/import_character.py` (same steps as Brikk, `docs/ASSET_PIPELINE.md`); write its `combat` + `motion` in `art/<id>/pack.json`; run `tests/tbrikk.js` adapted to the new id.

1. Ultimate cut-in queue (gameplay fires immediately; only presentation queues). Test with `tdet.js`-style determinism.
2. Save `ver` field + migration function; test old save loads unchanged.
3. Summon cinematic timeline engine with procedural beats per tier; keep result-before-animation rule.
4. Design 8 more unique kits (see C) in `design/roster/` via `tools/build_design.py`; probe each in the Preview.
5. Texture VFX player (`fx` op `k:"sheet"`) with procedural fallback, ready for VFX-* art.

## C. Combat roster expansion (50 characters)

Rule: every character has one hook nobody else has. Distribution target: R 14, E 12, L 10, M 7, S 4, Z 3.

| # | ID | Tier | Element / role | Unique hook | Status |
|---|---|---|---|---|---|
| 1 | brikk | R | crystal (ice) / tank | hop smash; Crystal Fortress self-shield + guard + piercing shards; Crystal Bastion front AoE stun + team barrier; Bastion Temper DEF stacks | SHIPPED (benchmark) |
| — | kaito, rook | R | — | removed from the game by user directive (git history) | REMOVED |
| 3 | mirei | E | ice / archer | ricochet arrows; freeze on 3rd bounce | DESIGN |
| 4 | seren | L | light / healer | shields scale with missing HP; cooldown reduction for team | DESIGN |
| 5 | vex | M | dark / assassin | targets back line; soul stacks → clones → execute; drains energy | DESIGN |
| 6 | oboro | S | nature / summoner | poison + gravity well + fox clone; chain detonation | DESIGN |
| 7 | null | Z | zero / swordsman | paradox stacks, time stop, transform, resets cooldowns | DESIGN |
| 8–50 | — | — | — | Ideas pool (pick, refine, make unique): mirror reflect (copy last enemy skill), chain lightning that grows per kill, berserker that gains attack as HP falls, bard tempo buffs on beat, gambler with dice-roll multiplier (gameplay RNG), trap-layer with delayed mines, puppeteer that controls an enemy for 2 s, blood mage paying HP for power, time-rewinder that restores ally HP to 3 s ago, shield-thrower bouncing between allies, alchemist mixing two statuses into a third, frost giant with charge-up, sniper with long wind-up and armor-pierce, monk combo counter, plague doctor spreading DoT on kill, star caller orbiting stars, sand clock that delays enemy skills, phoenix revive once, ink painter drawing zones, wolf pack summons | TODO |
