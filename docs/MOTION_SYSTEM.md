# Motion System V9 (implemented 2026-12-09)

Directive: `docs/spec/09_CHARACTER_MOTION_V9.md`. Code: `index.html`, search `Motion V9` (`MSTYLES`, `motOf`, `motionDash`, `motionImpact`, `dashTick`).

## Profile data
`pack.motion` in `art/<id>/pack.json`. Resolution: role base ← `pack.motion` ← `pack.motion[slot]` (`basic|skill|ult`) ← preview override.
Fields: `st` (style), `antic` (windup), `dash`, `atk`, `rec` (recovery), `ret` (return), `hop`/`lift`, `gap` (distance), `speed`, `path` (`line|arc|behind`), `hit` (impact frame time), `hitstop`, `shake`, `squash`, `trail` (`weapon|after`), `vfx` anchor, `proj` origin, `cam` (`zoom|punch`), `zoom`, `sfx` time, `anim` (strip), `face`, `cine` {dim, zoom, dur, slow, slowT}, `sig`, `request` (special-pose asset requests).

## Styles (16, `MSTYLES`)
Moving (`MMOVE`): dash, hop, jump, slam, blink, teleport, charge, combo, float.
In place: stand, proj, cast, area, transform, manifest, pose.
The engine draws the motion itself: tween, arc, afterimages, weapon trail, squash/stretch, teleport dissolve, flash, knockback, charge glow (`chargeFx`), manifest (`manifestFx`), camera zoom/punch, slow-motion (`SLO`), hitstop freeze, layered VFX scale.

## Rarity rules (checked by `tools/build_packs.py --check`)
- R: valid styles (simple, own profile).
- E/L: at least 2 distinct styles across basic/skill/ult.
- M/S/Z: 3 distinct styles + `ult.cine` + `sig` (signature).
Special poses go in `motion.request` → `docs/MOTION_ASSET_REQUESTS.json` (only for poses the engine cannot fake).

## Determinism and options
- Motion is presentation only. Damage fires from sim-time `evAt` at the profile time (`antic+dash+hit`), not from visual frames.
- Slow-motion `SLO` scales the frame loop for everything, so relative timing is unchanged; reduced motion disables slow-mo, zoom and shake; skip-anim/battle speed reuse the existing paths.
- Ult cinematics: `cineOk(d)` holds a lock `B.cineT`, so a second cinematic in that window is skipped (gameplay still fires).
- The same profile runs for player heroes and enemies (mirrored).
- Enemy difficulty (tier) never changes motion; only `vfxS` scales VFX size for bosses.

## Developer Motion Preview
Character Preview → MOTION style select, AS ENEMY, TIER, profile readout. `DEV.MSTYLES` lists styles.
