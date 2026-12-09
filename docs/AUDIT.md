# KAITO — Feature Audit, Architecture & Roadmap

Audit date: 2026-12-09 · branch `claude/kind-bell-avjlf1`
Scope: `index.html` (single-file game, ~3.6k lines), `art/`, `tools/`.
Method: code reading + Playwright runs at 1280×720 (PC) and 844×390 (phone landscape).
Rule: PASS only means the item was **run and observed**. Anything not run is marked NOT TESTED.

## 1. System audit

| System | Verdict | Problem today | Player impact | New direction | Priority |
|---|---|---|---|---|---|
| Character asset pipeline (`art/<id>/pack.json` → `art/packs.js`) | **KEEP** | — | New heroes ship without core edits (proven: Kaito re-imported with no logic change) | Add `*_shiny.png` loading; CI `--check` | P1 |
| Approved masters Kaito / Rook | **KEEP** | Only 2 heroes, both Rare | Collection is thin; higher rarities have no real character | External team: next heroes per the asset manifest | P1 |
| Battle loop (auto battle, waves, boss, energy, ult) | **IMPROVE** | Single 960×540 canvas, logic and render share one file | Works; hard to extend safely | Split logic / presentation modules when it moves off single-file | P2 |
| Combat motion (dash → strike at impact frame → return, afterimage, hit stop, shake) | **KEEP / IMPROVE** | Timings are global, not per class | Hits feel weighted; ranged and melee feel alike | Per-role timing table (wind-up, dash, impact, return) | P2 |
| Combat VFX (`eImpact`, per-element palettes, signature colours) | **IMPROVE** | Procedural canvas shapes, no texture sheets | Readable but not premium | Data-driven VFX engine that plays texture sheets from `art/vfx/` (manifest VFX-*) | P1 |
| Damage numbers | **IMPROVE** | Crit / heal / status types partly share one style | Hard to read crits vs normal at a glance | Typed number styles (normal, crit, heal, shield, DoT, miss/dodge/block/immune) with an on-screen cap | P2 |
| Ultimate cinematic (cut-in, dim, skill name) | **IMPROVE** | No visual queue when several ults fire together | Overlapping cut-ins | Cinematic timeline + queue | P2 |
| HUD (player level, wave, stage, currencies, speed, auto, stats meter) | **KEEP** | — | — | Polish only | P3 |
| Battle background (Lantern Dojo, 1 world painted in code) | **REDESIGN** | Single flat layer; other worlds reuse older code scenes | Worlds feel samey | Parallax layers from art team (BG-DOJO-L0..L3, BG-WORLDS-2-6) | P1 |
| Window skin (gold double frame, plaques) | **IMPROVE** | CSS frame | Consistent, but not a textured frame | Swap to 9-slice art (UI-FRAME-WINDOW, UI-BTN-SET) | P1 |
| Summon flow (banners, rates, pity, x1/x10/x50, auto) | **KEEP** | — | Pity and rates are real and shown | Summon history list | P3 |
| Summon reveal cinematic | **IMPROVE** (done this round) | Low tiers had no reveal; no shiny | — | Rarity hint beams, shiny tell, reveal for every NEW/shiny pull, pack backdrop, summon artwork slot | P1 |
| Shiny variant | **NEW** (this round) | — | — | 1/64, palette-shift fallback, sparkles in battle, badges | P1 |
| Rarity ladder R/E/L/M/S/Z | **KEEP (decision)** | Spec proposes Common…Divine | — | Map: R=Rare, E=Epic, L=Legendary, M=Mythic, S=Secret, Z=Divine-tier "Zero". Adding Common would add a low-value pull tier; **not recommended** | — |
| Victory screen | **REBUILD** (done this round) | Was a toast | Rewards felt invisible | Stars, MVP, damage share, time, kills, count-up rewards, rare-drop beam, next / replay / auto-next | P1 |
| Fighter detail, Heroes grid, Story, Inventory, Pets, Rewards | **KEEP / IMPROVE** | Some lists are long scroll grids | OK | Team presets, compare, favourites | P4 |
| Gear / Trait / Potential / Evolution / Awakening | **KEEP** | — | Real stat effects | Jackpot presentation for rare traits | P5 |
| Offline progress | **IMPROVE** | Uses `lastSeen`; no clock-rollback guard | Device clock exploit possible | Monotonic guard and cap | P6 |
| Audio | **IMPROVE** | Synth SFX, no mixer channels | Single volume | Mixer: music / UI / combat / cinematic | P7 |
| Save | **IMPROVE** | Key `psc_save_v1`; sanitize on load, no explicit version field | Risky on schema change | `ver` field + migration steps | P2 |
| Dev tools (`#dev`) | **NEW** (this round) | — | — | Reveal previews (labelled), combat cheats, FPS, reset | — |
| Multiplayer (guild, PvP, trade) | **BLOCKED** | No backend | — | Wait for server | P8 |

## 2. Architecture (current)

```
art/<id>/pack.json + forms.json + *.png ──tools/build_packs.py──▶ art/packs.js ─┐
                                                                                 ▼
index.html: data (HEROES/KIT built from packs) → registerChar → sprite loader (regSpr)
            → battle sim (update/unitTick/hit, fixed dt × speed) → render (canvas 960×540)
            → presentation (VFX fx list, cinematics, DOM windows) → save (localStorage)
```

* Summon results are computed and saved **before** any animation (`summon()` → `save()` → `playGacha`).
  Skip only shortens the presentation. Dev previews use `pv:1` and never touch the save.
* Damage is applied at the animation `impact` frame, by sim time (not FPS).

## 3. Roadmap (re-ordered)

1. **P1 Vertical slice look**: plug the P1 art from `docs/ASSET_REQUESTS.md` (parallax dojo, frames, rarity frames, VFX sheets, summon art, boss) into a texture-based VFX player and parallax renderer.
2. **P2 Combat feel**: per-role timing table, typed damage numbers with cap, ultimate queue, boss phase transition + telegraphs.
3. **P2 Save versioning** and offline-time guard.
4. **P3 Summon polish**: history, per-tier SFX, collection replay of reveals.
5. **P4 Heroes**: team presets, compare, favourites, formation drag-swap animation.
6. **P5–P7** as listed in the spec; **P8** blocked on backend.

## 4. Test report (this round)

| Test | Result |
|---|---|
| Load with Kaito + Rook packs, no console errors | PASS (Playwright, `ERR []`) |
| Kaito battle from pack: sprites, dash, damage dealt (Kaito 235 / Rook 321 dmg in wave 1–2) | PASS |
| Shiny forced (`__shy=1`): save gets `shiny:1`, reveal tinted + SHINY badge, battle sprite tinted + sparkles | PASS (screenshots) |
| Victory screen PC 1280×720 and phone 844×390, NEXT advances stage 0→1, panel removed | PASS |
| Dev reveal previews L / M / S / Z / Shiny / x10 render, no errors | PASS (screenshots) |
| Asset validator: 2 packs, 0 errors | PASS |
| Real-device performance (60 FPS target on phone) | NOT TESTED (headless only; FPS counter added for manual checks) |
| Audio | NOT TESTED (headless) |
| Gameplay / VFX / summon video recordings | BLOCKED (no screen-recording in this environment; screenshots provided instead) |

## 5. Known issues

* Shiny uses an engine palette shift until dedicated `*_shiny.png` art arrives; some colours (skin) shift too.
* Summon reveal uses `base_profile.png` until `summon.png` is delivered (manifest CHR-*-SUMMON).
* Several world backgrounds are still procedural; only the Dojo was redone.
* `index.html` is one large file; a module split is recommended before the team grows.
* Legacy code-drawn Kaito (`KRIG`) is still in the file but only runs if no Kaito pack is installed.
