# Browser tests (Playwright, headless Chromium)

Start a static server from the repo root, then run any test with node:

```bash
cd /home/user/Game && (setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 &)
```

```bash
cd tests && OUT=/tmp node tdet.js
```

| file | checks | pass condition |
|---|---|---|
| te2.js | page loads with packs | prints `[]` (no console errors) |
| tdet.js | seeded 40 s battle, effects quality LOW vs ULTRA | `SAME true` |
| tbrikk.js | Brikk real battle: hop/attack timing, skill shield+shards, ult AoE+team barrier, hit, guard, death, victory, GIF frames (`gif_*.png`) | `ERR []`, `damageAt` ≈ `predictedImpact`, `cancelled []` |
| tbrikk_ui.js | starter, collection card, detail portrait, summon reveal | `ERR []`, `saveSame true` |
| tperf.js | 10-min soak heap + ms/frame per effects quality | heap flat, `ERR []` |
| tpv.js | Character Preview Tool does not change the save | `save keys changed ... []` |
| tds.js | each installed character × 3 forms: basic / skill / ult produce different mechanics; preview does not change the save | one line per character; only `lastSeen` may differ |
| tenemy.js | V8 hero-vs-hero enemies (generator, budget, caps, ult gap, boss phases, cine lock, batch) + V9 motion styles on both sides; screenshots `en_*.png` | `ERR []`, `invalid []`, `minGap ≥ gap`, `saveObjUnchanged true` |
| tsummon_v2.js | Screen 002 Summon (UI kit V2): 72 assets, tabs, pity 0-100%, x1/x10/x50 costs + history, auto/skip/sell, rates/history, gacha, layout overlap + landscape phones; screenshots `s2_*.png` | `ERR []`, no overlap, all costs match |
| tbattle_v10.js | V10 battle screen from the UI pack: layout vs 2x2 field, UI images load, every control + window, card/boss bars follow live values, banner, FPS sample; screenshots `b10_*.png` | `ERR []`, `broken []`, all `pages` true |

Tests use the `#dev` hash, which exposes `window.DEV` (getters for S, B, HEROES and helpers). Never ship features that depend on `DEV`.
