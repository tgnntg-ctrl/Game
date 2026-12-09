# Main Battle Screen V10 — built from the PIXEL SPIRIT CLASH Main Battle UI pack (2026-12-09)

Target: **Visual Master V02** (`docs/reference/visual_master_v02.png`, 1344×756). The master is a reference only; it is **not** used as a background.
Assets: `art/ui/battle/**` (153 files, imported and repaired by `tools/import_ui_pack.py`, QC in `docs/UI_PACK_QC.md`).
Delivery docs + manifest + crop data: `raw/ui_battle_v02/`. The 22 MB PART02 source sheets are not committed (kept with the ZIPs); the import tool reads them from the extracted folder.

![before / after / master](media/v10_before_after_master.png)

## Coordinate system
Game stage is 960×540; the master is 1344×756 = exactly 1.4×. Every HUD position was taken from the master and divided by 1.4.

## What is built (real components, live values)
| area | implementation | data source |
|---|---|---|
| background | `bg/ruins_arena` drawn on canvas with slow camera drift; `bg/ground_circle` (screen blend, pulsing) at the arena centre; ambient fireflies; radial vignette grade | canvas `v10Bg`, `v10Grade` |
| player block | avatar frame + live portrait of team leader, level badge, info plate with name, EXP bar | `S.plv`, `S.pxp`, `S.team[0]` |
| stage plate | `hud/stage_panel`, "STAGE w-s", wave, elite/boss tag | `hud()` |
| currency | `hud/pill_plus` pills with gold / gem icons, settings gear → Settings window | `S.gold`, `S.gems` |
| boss bar | `hud/boss_frame` + `hud/boss_fill`, name, tier, phase diamonds, shield overlay | `bossHud()` from the live boss unit |
| unit overhead UI | gold/red bar frames with crystal fills, energy bar, shield overlay, role icon, element icon, elite badge | canvas `v10Bars` per unit |
| hero cards | rarity frame (`rarity/<R..Z>`), portrait, cooldown veil, READY glow (`cards/ready_glow`, screen), label READY / skill seconds / energy %, HP + energy fills, KO state | `updCards()` from `B.heroes` |
| controls | AUTO, speed 1X/2X/3X, PAUSE/PLAY, NEXT/FARM on `cards/badge_square` frames with pack icons, active glow state | `S.autoSk`, `S.speed`, `PAUSED`, `S.next` |
| DPS panel | `ctrl/panel`, total DPS + per-hero bars with role icons, collapsible | `B.dmg` |
| navigation | primary dock (Heroes, Summon, Inventory, Quests, Shop) + secondary tray (Pets, Story, Challenges, Rewards, Collection, More), collapse tab | `openM(page)` |
| combat feedback | italic outlined damage numbers; `vfx/critical_burst` on crits; wave/elite/boss banner on `vfx/combo_plate` + `vfx/wave_sweep` | `hit()`, `B.banner` |
| formation | 2×2 per side from the master: heroes (372,405) (396,300) (214,398) (244,296); enemies mirrored; boss front-lower | `HPOS`, `EPOS`, `EPOSB` |
| character scale | `USCALE = 1.5` → Brikk body ≈ 132 px of 540 (24%), matching the master's figures | `sht.k` |

Gameplay logic, save data and all element ids used by the game logic are unchanged. The old HUD is hidden in V10 mode, not deleted (`#game.v10`).

## Tests (real runs, `tests/tbattle_v10.js`, headless Chromium 1344×756)
| check | result |
|---|---|
| console / page errors | `ERR []` |
| UI images in DOM loaded | 27 / 27, broken [] ; HTTP errors on `/art/ui/` [] |
| HUD over the 2×2 battle area (150..810 × 190..420) | only `#dock2` touches the bottom-left corner by 2 px (same place as in the master) |
| all 11 windows open from dock / gear | heroes, summon, bag, quests, shop, pets, stages, play, rewards, index, settings: all `true` |
| speed / auto / next toggles change game state | `1→2`, label `2X`; auto `true→false`; next `true→false` |
| pause freezes the simulation | `B.t` advanced 0.000 s in 0.6 s while paused |
| DPS panel and dock collapse and re-open | `true` / `true` (a bug where the collapsed DPS chevron was clipped and could not be reopened was found by this test and fixed) |
| card bars follow real values | HP bar 96.383 % vs unit 96.4 %; energy 22 % vs 22; label `3s` = skill cooldown |
| boss wave (stage 1-5 wave 3) | boss spawned, boss HUD visible, name "Boss · Brikk", fill follows HP |
| FPS (headless, software rendering) | ~39–41 fps sampled; real-device FPS **NOT TESTED** |

Regression after the rebuild (same day): `te2` ERR [] · `tdet` SAME true (LOW vs ULTRA identical; absolute damage numbers changed because the formation moved) · `tpv` save keys changed [] · `tbrikk_ui` ERR [] (after renaming the avatar's `data-id` to `data-hid`, which the test's hero-card selector had matched) · `tbrikk` ERR [] (dash travel now 184 px, was 118, because the sides are further apart) · `tenemy` ERR [].

## Still different from the Visual Master (honest list)
1. **Roster:** the master shows 8 different heroes; the game has only Brikk, so both teams are Brikk. Cards 2–4 are empty slots in real play. `b10_formation4.png` is a dev-only screenshot with 4 Brikk instances to check the 2×2 layout.
2. **Background layers:** the pack has one flat background image. Parallax is only a small drift of the whole image; no separate sky / mid / foreground layers, so no foreground occlusion.
3. **World name vs. environment:** stage 1 is still named "Lantern Dojo" in game data while the delivered environment is ancient ruins. Every story/tower/arena/raid battle now uses the ruins environment; other world environments were not delivered.
4. **Stamina currency:** the master shows a third currency (stamina). The game has no stamina, so only gold and gems are shown (the icon is imported for later).
5. **Card art:** the master's cards are gold frames; the game uses the rarity frames so each tier has its own frame (Brikk = Rare, blue steel). The gold `cards/frame` is used for empty slots.
6. **Fonts:** Cinzel (stage title, banner) + Kanit (labels, numbers). The master's exact fonts are not specified in the pack.
7. **Status icons:** 24 icons imported; the unit overhead status row is not wired yet (statuses still draw the old small markers).
8. **Other windows** (Heroes, Summon, Inventory, …) still use the old retro UI. They were not rebuilt: the directive says to finish the battle screen first.
