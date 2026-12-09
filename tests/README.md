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
| te2.js | page loads with packs + design roster | prints `[]` (no console errors) |
| tdet.js | seeded 40 s battle, effects quality LOW vs ULTRA | `SAME true` |
| tkit.js | Kaito/Rook ultimates for all forms, marks / armor break / detonation | `ERR []` + screenshots in $OUT |
| tpv.js | Character Preview Tool does not change the save | `save keys changed ... []` |
| tds.js | 6 representative characters × 3 forms: basic / skill / ult each produce different mechanics | one line per character; only `lastSeen` may differ |

Tests use the `#dev` hash, which exposes `window.DEV` (getters for S, B, HEROES and helpers). Never ship features that depend on `DEV`.
