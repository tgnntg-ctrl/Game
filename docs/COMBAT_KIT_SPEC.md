# Combat Kit Spec (data-driven unique character combat)

Source of truth for the engine in `index.html` (search `/* ---------- Combat Kit Engine`).
Directive: `docs/spec/04_UNIQUE_COMBAT_DIRECTIVE.md`.

## 1. Where a kit lives

`art/<id>/pack.json` → key `combat`. `tools/build_packs.py` validates and bundles it into `art/packs.js`.
At runtime, `mkHero` copies `HEROES[id].pack.combat` to `u.kit`. A unit without `kit` uses the legacy
generic `basic()` / `castSkill()` paths. Design-only characters (no art yet) live in `design/roster/*.json`
→ `art/design_roster.js` (`window.DESIGN_ROSTER`). They are loaded only by the Character Preview Tool,
and are **not** in the summon pool.

```jsonc
"combat": {
  "energy": {"basic":12, "hit":4, "kill":10},          // energy gain profile (optional)
  "basic":  { "every":3, "tl":{...}, "alt":{...} },      // tl = normal basic; alt = every Nth basic
  "skill":  [ {timeline}, {timeline}, {timeline} ],      // index = form (base, evo, max); last one reused
  "ult":    [ {timeline}, {timeline}, {timeline} ],
  "passive":[ {"on":"kill", "cd":2, "once":false, "chance":1, "hp":0.3, "tl":{...}} ]
}
```

## 2. Timeline

```jsonc
{ "target":"front", "dur":0.9, "steps":[ {"at":0, "op":"dash"}, {"at":"impact", "op":"hit", "m":1.2},
                                          {"at":"impact+0.12", "op":"status", "k":"mark", "n":1} ] }
```

- `at`: seconds from the start of the cast, or `"impact"` / `"impact+s"`. Impact = dash lead time + `tm.hit`
  (the hit frame of the sprite's timing). Because of this, art timing changes never shift balance.
- Each step is scheduled with `evAt()` on the **sim-time** queue `B.ev`, which runs in `cevTick()` inside `update()`.
  This means 1x/2x/3x speed and frame rate never change results.
- `target` is resolved once at cast; a step can override it with `tg`.

## 3. Ops (21) — `KOPS`

| op | key params | effect |
|---|---|---|
| dash | dur, hold, back, force | melee dash to target (ignored for ranged unless force) |
| pose | anim (`atk`/`skl`/`sk2`), d | play an animation pose |
| hit | m, n, gap, tg, splash, r, plus kHit opts | n hits of m×ATK |
| proj | m, spd, k (`blade`/orb), pierce, w, ric, ricM, col, sz | travelling projectile; damage lands on arrival (sim-time) |
| aoe | m, r, at (`self`/target), delay, shake | area damage (ellipse r) |
| status | k, n, t, v, tg | apply a status (see 4) |
| detonate | k (`mark`/`brk`), m, chain, col | consume stacks: m×stacks dmg, optional chain splash |
| shield | hp or m, tg | shield = maxHp×hp or ATK×m |
| heal | m, tg | heal |
| buff | k (`atkP`/`spdP`/`critP`), v, t, tg, label | timed buff, auto-reverted |
| energy | v, tg | +/- energy |
| cdm | v, tg | reduce skill cooldown |
| stack | k, v, max, reset | per-unit counters (`u.stk`), usable as a condition |
| gravity | t, m, r, col | pull non-boss foes to a point, tick dmg, then restore positions |
| timeslow | t, v | slow all foes + overlay |
| clone | t, iv, m, target, col | after-image clone that hits every iv seconds |
| transform | atkP, spdP, t, col, label | timed power-up + aura |
| stop | s | hit-stop (visual; respects reduced motion) |
| shake | v | screen shake |
| fx | k (`slash`/`cross`/`quake`/`pillar`/`flash`/`burst`/…), on, col, q | visual only; `q` = minimum effects quality |
| text | s, col | floating label |

Rule: ops other than `fx`/`stop`/`shake`/`text` may change state. Visual ops never use `Math.random`
(they use `VR`), so effects quality LOW vs ULTRA gives identical results (tested: `tdet.js`).

## 4. Statuses — `addStatus`

| k | behaviour |
|---|---|
| burn / bleed / poison | damage over time; poison ticks in `unitTick` |
| stun | skip actions for t |
| freeze | stun + ice tint |
| slow | `u.slw` multiplies cooldown progress |
| brk | armor break; stacks n; each stack +v% damage taken (`hit()`) |
| mark | stacks n; consumed by `detonate` |

Icons: `statusIcons()` (◆ mark, ▼n brk, freeze glow, slow, poison, transform aura).

## 5. Passive triggers — `kitOn(u, ev, info)`

`start` (wave start), `hit`, `crit`, `kill`, `hurt`, `dodge`, `lowhp` (with `hp` threshold).
Options: `cd`, `once` (per wave), `chance` (gameplay RNG). Passive hits carry `o.pas` and never retrigger passives.

## 6. Targeting — `kTarget`

`front, back, lowest, highest, marked, random, all, self, ally, team, attacker, cur`.
`attacker` needs `{src}` (passed by `runKit` from the trigger).

## 7. Determinism rules (must never be broken)

1. Gameplay = `update(dt)` with sim time only. All damage, status and positions happen via `B.ev` or direct sim code.
2. `Math.random` inside `render()`/`updCards()` is swapped to `VR`. Visual helpers are wrapped with `vis()`.
3. Wave end waits for `!simBusy()` (pending hits or events), never for visual fx.
4. Effects quality (`S.set.fxq` 0..3), reduced motion (`S.set.rmo`), skip cut-in (`S.set.cutin`) and skip summon
   animation (`S.set.skipAnim`) must not change results. Test: `tdet.js` (seeded RNG, LOW vs ULTRA → same damage/kills).

## 8. Adding a new character (checklist)

1. `design/roster/<id>.json` (or `art/<id>/pack.json` when art exists) with a `combat` block. Unique hook required:
   no two characters may share the same basic + skill + ult combination.
2. `python3 -I tools/build_design.py` (or `build_packs.py --check`). 0 errors.
3. Open #dev → CHARACTER PREVIEW, test each form: basic / skill / ult / passive.
4. Run `tds.js`-style mechanic probe (dmg, status, stacks) and `tdet.js` determinism.
5. Add asset rows to `tools/gen_requests.py` → regenerate `docs/ASSET_REQUESTS.md`.
