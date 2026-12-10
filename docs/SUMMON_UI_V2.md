# SCREEN 002 — Summon UI (V2 modern UI kit)

Source: `PIXEL_SPIRIT_CLASH_SCREEN_002_UI_ASSETS_V03_CLEAN` PART_01 + PART_02 (72 assets). The earlier Summon packs (rejected) were removed.
Import + QC: `python3 -I tools/import_summon_v3.py <dir with PART_01/PART_02>` → `art/ui/s2/*.png` (names = file names minus `ui_002_`), `art/ui/s2/manifest.json`, `docs/UI_SUMMON_QC.md`.
**The approved Summon Visual Master image is NOT inside the archives**, so the layout follows the written directive + `UI_LAYOUT_SPEC`, not a pixel comparison with the master. Send the master to get a real side-by-side.

## Shared UI kit (index.html, CSS `UI KIT v2`, JS object `KU`)
All screens must compose these; nothing is Summon-specific.
| Component | API / class | 9-slice source (slice px, source px) |
|---|---|---|
| Modal | `KU.modal(inner,{title,cur,tools})` `.k-modal .k-bg .k-frame .k-plate` | panel bg 38 · frame 44 · title plate 3-slice 68 |
| Header / title | `.k-plate` | 07a_03 |
| Panels | `.k-side .k-info .k-bnf .k-chip` | 07a_06/07/05, 07d_11 |
| Buttons | `KU.btn({c:x1/x10/x50/navy,dis})` layers: base, glow, shine, hover, label | 07c_01..05 (34/30), glow 07c_06..08, hover 07c_09, shine 07c_10 |
| Tabs | `KU.tab()` layers: base, hover, selected glow, indicator, badge, dot | 07b_01..04/07/08 (38/30), glow 07b_05 |
| Checkbox / toggle | `KU.cb()` `KU.tg()` (two stacked images, cross-fade) | 07c_11..15 |
| Dropdown | `KU.dd()` + list | 07c_16 (24/48) |
| Progress bar | `KU.bar(p,kind)` fill clipped by `clip-path`, ease-out, shine, 100% glow+marker+sparkle | frame 07d_01 (no centre fill), fills 07d_02..05 |
| Currency | `KU.cur()` | 07a_08 3-slice (74/26) |
| Tooltip | `data-ktip` + one floating `.k-tip` | 07d_11 |
| Badge | `KU.badge()` / tab badges | 07b_09..12, 07c_18 |
| Card | `KU.card()` (boost / active mint), `KU.fc()` (character) | 07d_06/07 |
| Notification | `KU.note()` | 07d_11 |
Dev sheet of every component at several sizes / states: `window.kitDemo()` or open with `#kit`.
Pixel art is drawn with the browser's smooth filter when the 9-slice is scaled down (art is ~3× oversampled; `image-rendering:pixelated` was visibly worse at non-integer scale). Sprites in banner/cards use `pixelated`.

## Summon window (`pSummonK`, `#modal.ks`)
Header (title plate, gems/gold, History, Rates, Close) · 4 banner tabs (Global / Selection / Limited / ZERO Gate) · banner with **separate replaceable layers** (`data-layer` = bg, rays, circle, art, vfx, text, rarity, feat, timer) · pity bars (MYSTIC /150, SECRET /600 from `S.pity`) · Auto Summon (toggle) · Auto Sell (dropdown R/E/L → `S.asell`) · Skip Animation (checkbox → `S.set.skipAnim`) · Summon ×1/×10/×50 (cost from `sumCost`, disabled when gems are short) · Gems & Boosts (gem exchange, Super/Ultra Lucky, Gold Shop) · Recent pulls · Rates pop-up (live `heroRates()`) · History pop-up (new `S.sumH`, last 40 pulls).
Countdowns tick every second (`data-cd`: Global = next hour, ZERO Gate = midnight, Limited = next Monday, Selection = none).
Game logic unchanged: `summon()`, `gachaTier`, `heroRates`, `sumCost` untouched; only additions are the **Limited banner** (display + featured list, same rates as Global — needs a design decision), `S.sumH` history, and the label `MYTHIC` → `MYSTIC` everywhere in UI text (id `M` unchanged).
Rollback: open `index.html?oldsum#dev` to get the previous Summon window (`pSummonLegacy`). Git checkpoint `checkpoint/pre-ui-v2`.

## Tests — `tests/tsummon_v2.js` (headless Chromium, real clicks)
See the report in the chat / `docs/media/s2_*.png`. Not covered: real touch devices, real-device FPS, sound.

## Remaining issues / Gemini needs
- Approved Summon master image (layout not verified against it). 
- Banner illustrations: only temporary composition (Brikk art + pack circle); roster has 1 hero so Featured/Rates show a single unit.
- Missing assets: banner art per banner, ZERO Gate cosmic backdrop, Limited banner art, rarity tag art for the six tiers (currently CSS text chips), tooltip/notification-specific frame (currently reuses the small info container), gacha reveal overlay in the new style (legacy gold/purple UI still used for the reveal), history/rates window headers variants.
- LEGEND and ZERO pity fills are unused (the game has pity only for MYSTIC and SECRET).
- Smallest text on a 844×390 phone ≈ 7.9 px (decorative badges), primary text ≥ 9.4 px.
