# Enemy System V8 — Hero vs Hero (implemented 2026-12-09)

Directive: `docs/spec/08_HERO_VS_HERO_ENEMY_V8.md` (verbatim). Code: `index.html`, search `Enemy System V8`.

## Rules implemented
- **No monster roster.** Every enemy in story waves, tower, raid, arena and summoned adds is a hero from `HEROES` built by `mkFoeHero(spec,pos)`.
  Old `WORLDS` mob tables and `mkEnemy` remain in the file but are no longer called for spawning.
- **Shared definition, separate instance.** The foe reuses the hero's frames, VFX, portrait and combat kit through `heroSpr`; it gets its own unit object (`side:1, foe:1, hid, tier`). Player base stats are never read-modified (test `heroBaseStatsUntouched`).
- **Facing.** Side 1 is mirrored in `drawUnit`; motion uses `dir=-1` so dashes, hops and weapon trails point left (test `movesLeft`, `weaponFacesLeft`).

## Generator — `genEnemyTeam(o)`
Inputs: `idx` (stage index → world/chapter/stage), `wave`, `mode` (`stage|tower|raid|arena|sim`), `hard`, `diff`, `bossTier`, `seed`.
Seeded by `eRng` (mulberry32) with `eHash` (FNV) of stage/wave/hard/progress, so the same input always gives the same team.

1. `stageSlots` — composition per wave (front/back rows, boss slot on wave 3 of stage 5, elites on later waves).
2. Hero pick — weighted by world rarity weights `ERW`, role balance (tank front, others back) and synergy tags from `kitTags(id)` (cc, shield, heal, burst, aoe).
3. Tier — `ETIER`: normal, elite, advanced, mini-boss, boss, lboss (legendary boss), raid, endgame. Tier multiplies hp/atk/def/spd/crit, skill mult `skM`, energy gain `enG`, cooldown, AI aggression, scale, boss flag and phase list. Tier is independent of hero rarity.
4. **Power budget** — `stageBudget = ETYPEP × 1.22^lvl × EKITF(.72) × EDIFF`. Each slot solves its scale `k` so `ePow(stats)` equals the slot share. Result: `total == budget` (checked over 221 configurations, 0 invalid).
5. **Caps** `ECAP(world)` for cc / heal / shield / burst per wave. Over-cap slots get `noCC`, `healM`, `shM` or reduced `enG`, listed in `warn`.
6. **Ult gate** — `ultGap` = 6 s (world 1), 4 s (worlds 2–3), 2.5 s later. `eUltOk(u)` blocks an enemy ultimate until `B.eUltT`. A new wave cannot ult before 3 s (world 1) or 1.5 s.

Difficulty follows the stage index and `S.st.stages` progression, never the player's power.

## Bosses
`tier.boss` heroes get scale ×1.36, aura (`bossGround`), lighting (`bossLight`), entrance (`bossIntro`: portrait cut-in or banner, camera zoom, shake), tier name and phase diamonds on the HP bar, enhanced VFX (`vfxS`), and phases (`PHASEP` via `phaseTick`):
- 66 %: PHASE 2 — shield 10 % max HP + immediate ultimate.
- 33 %: PHASE 3 — enrage (ATK/SPD +20 %), skill reset, summon 2 adds (`bossAdds`).
- lboss/raid/endgame add final and last-stand phases.
Pattern: after an ultimate a boss casts its skill 1.1 s later (follow-up). Rewards use the existing stage-clear/boss reward path.

## Developer tools
- **Enemy Lab** (`#dev` → ENEMY LAB, `openELab`): stage, wave, mode, difficulty, boss tier, hard, seed, random seed; GENERATE (power check, caps, warnings), FIGHT (preview, no save), BOSS FIGHT, ENEMY BASIC/SKILL/ULT, BATCH.
- `simBattle(G,team,max)` headless sim at dt 1/20; `eBatch(o)` gives win rate, avg duration, timeouts, damage by side and by tier, budget, and spikes (win-rate drop > .35 between neighbouring stages, or > 2× duration). The save object is restored and compared after a batch.
- Character Preview: AS ENEMY toggle + tier select.

## Test — `tests/tenemy.js` (see REPORT §9)
