# UI Pack QC — PIXEL SPIRIT CLASH Main Battle UI (imported 2026-12-09)

Imported 153 assets into `art/ui/battle/` with `tools/import_ui_pack.py`. Delivered manifest lists 130 paths (123 assets + duplicates).

## Problems found in the delivery (the pack QC report says 100% PASS; these are real defects)
- 7 files held several sprites in one PNG: `nav_icon_achievements` (3), `nav_icon_arena` (4), `nav_icon_quests` (3), `nav_icon_shop` (2), `vfx_combat_guard_impact` (4), `vfx_combat_super_critical_burst` (2), `status_attack_up` (the whole 24-icon sheet). Split with an alpha XY-cut; the delivered alpha matte is kept, nothing redrawn.
- File names did not match content: 8 of the 12 single nav icons, all 7 VFX in `vfx/`, 2 role icons (`role_icon_07/08` are fire/water elements) and 1 element icon (`element_icon_07` is a winged sword = role). Renamed by content after checking `ui_001_pack03_navigation_icons_v01`, `pack06b`, `pack06d`.
- README says 20 nav icons and 24 status icons; only 12 and 1 files were delivered. After splitting: 20 and 24.
- Background is one flat painting (`battle_environment.png`); no separate sky / mid / ground / foreground layers. Parallax is limited to a small camera drift on the whole image. **Layered BG: not delivered.**
- `combat_feedback/` duplicates `vfx/`, and `dynamic_bars/dyn_bar_fill_*` duplicate `combat_bars` fills: not imported twice.

## Technical checks (all 153 imported files)
- Unhandled manifest paths: none
- Sprites with opaque pixels touching the image edge (possible clipped crop): none
- Green spill / black matte: none found (corner pixels transparent, no RGB(0,255,0) fringe).

| asset | size | blend | layer | source | note |
|---|---|---|---|---|---|
| `bars/badge_elite` | 96×65 | normal | HUD/UNIT_UI | `combat_bar_asset_12.png` | renamed by content |
| `bars/dyn_frame_a` | 200×68 | normal | HUD/UNIT_UI | `dyn_bar_frame_01.png` | renamed by content |
| `bars/dyn_frame_b` | 200×63 | normal | HUD/UNIT_UI | `dyn_bar_frame_02.png` | renamed by content |
| `bars/dyn_frame_rune` | 200×109 | normal | HUD/UNIT_UI | `dyn_bar_frame_03.png` | renamed by content |
| `bars/fill_blue` | 200×44 | normal | HUD/UNIT_UI | `combat_bar_asset_08.png` | renamed by content |
| `bars/fill_cyan` | 200×54 | normal | HUD/UNIT_UI | `combat_bar_asset_10.png` | renamed by content |
| `bars/fill_gold` | 200×44 | normal | HUD/UNIT_UI | `combat_bar_asset_09.png` | renamed by content |
| `bars/fill_green` | 200×45 | normal | HUD/UNIT_UI | `combat_bar_asset_04.png` | renamed by content |
| `bars/fill_orange` | 200×44 | normal | HUD/UNIT_UI | `combat_bar_asset_11.png` | renamed by content |
| `bars/fill_purple` | 200×44 | normal | HUD/UNIT_UI | `combat_bar_asset_06.png` | renamed by content |
| `bars/fill_red` | 200×44 | normal | HUD/UNIT_UI | `combat_bar_asset_05.png` | renamed by content |
| `bars/frame_boss` | 200×71 | normal | HUD/UNIT_UI | `combat_bar_asset_03.png` | renamed by content |
| `bars/frame_dark` | 200×58 | normal | HUD/UNIT_UI | `combat_bar_asset_07.png` | renamed by content |
| `bars/frame_gold` | 200×59 | normal | HUD/UNIT_UI | `combat_bar_asset_01.png` | renamed by content |
| `bars/frame_red` | 200×59 | normal | HUD/UNIT_UI | `combat_bar_asset_02.png` | renamed by content |
| `bars/ring_dark` | 139×140 | normal | HUD/UNIT_UI | `dyn_cooldown_mask_01.png` | renamed by content |
| `bars/ring_glow` | 140×139 | screen | HUD/UNIT_UI | `dyn_cooldown_mask_02.png` | renamed by content |
| `bars/sparkle` | 104×110 | screen | HUD/UNIT_UI | `dyn_cooldown_mask_03.png` | renamed by content |
| `bars/sweep` | 200×192 | screen | HUD/UNIT_UI | `dyn_cooldown_mask_04.png` | renamed by content |
| `bg/ground_circle` | 560×250 | screen | BG | `magical_ground_circle.png` | renamed by content |
| `bg/ruins_arena` | 1344×756 | normal | BG | `battle_environment.png` | renamed by content |
| `cards/badge_diamond` | 96×96 | normal | HUD | `char_card_badge_e.png` | renamed by content |
| `cards/badge_hex` | 96×82 | normal | HUD | `char_card_badge_a.png` | renamed by content |
| `cards/badge_ribbon` | 96×37 | normal | HUD | `char_card_badge_c.png` | renamed by content |
| `cards/badge_round` | 95×96 | normal | HUD | `char_card_badge_b.png` | renamed by content |
| `cards/badge_square` | 96×95 | normal | HUD | `char_card_badge_d.png` | renamed by content |
| `cards/cooldown` | 146×200 | normal | HUD | `char_card_frame_05.png` | renamed by content |
| `cards/dead` | 145×200 | normal | HUD | `char_card_slot_alt.png` | renamed by content |
| `cards/frame` | 146×200 | normal | HUD | `char_card_frame_01.png` | renamed by content |
| `cards/frame_ornate` | 141×200 | normal | HUD | `char_card_frame_03.png` | renamed by content |
| `cards/frame_selected` | 148×200 | normal | HUD | `char_card_frame_02.png` | renamed by content |
| `cards/locked` | 154×200 | normal | HUD | `char_card_frame_06.png` | renamed by content |
| `cards/ready_glow` | 149×200 | screen | HUD | `char_card_frame_04.png` | renamed by content |
| `ctrl/btn` | 140×81 | normal | HUD | `ctrl_battle_item_01.png` | renamed by content |
| `ctrl/btn_active` | 140×86 | normal | HUD | `ctrl_battle_item_02.png` | renamed by content |
| `ctrl/btn_bronze` | 140×81 | normal | HUD | `ctrl_battle_item_03.png` | renamed by content |
| `ctrl/btn_disabled` | 140×82 | normal | HUD | `ctrl_battle_item_04.png` | renamed by content |
| `ctrl/btn_gold` | 140×86 | normal | HUD | `ctrl_battle_item_07.png` | renamed by content |
| `ctrl/btn_hover` | 140×81 | normal | HUD | `ctrl_battle_item_06.png` | renamed by content |
| `ctrl/btn_off` | 140×82 | normal | HUD | `ctrl_battle_item_09.png` | renamed by content |
| `ctrl/btn_pressed` | 140×80 | normal | HUD | `ctrl_battle_item_08.png` | renamed by content |
| `ctrl/chev_down` | 64×63 | normal | HUD | `ctrl_battle_item_19.png` | renamed by content |
| `ctrl/chev_up` | 64×63 | normal | HUD | `ctrl_battle_item_18.png` | renamed by content |
| `ctrl/ic_auto` | 77×80 | normal | HUD | `ctrl_battle_item_05.png` | renamed by content |
| `ctrl/ic_pause` | 65×80 | normal | HUD | `ctrl_battle_item_11.png` | renamed by content |
| `ctrl/ic_play` | 68×80 | normal | HUD | `ctrl_battle_item_12.png` | renamed by content |
| `ctrl/ic_retry` | 78×80 | normal | HUD | `ctrl_battle_item_14.png` | renamed by content |
| `ctrl/ic_skip` | 80×67 | normal | HUD | `ctrl_battle_item_13.png` | renamed by content |
| `ctrl/ic_speed` | 80×70 | normal | HUD | `ctrl_battle_item_10.png` | renamed by content |
| `ctrl/ic_ult` | 79×80 | normal | HUD | `ctrl_battle_item_15.png` | renamed by content |
| `ctrl/mini_bars` | 240×34 | normal | HUD | `ctrl_battle_item_17.png` | renamed by content |
| `ctrl/panel` | 198×165 | normal | HUD | `ctrl_battle_item_16.png` | renamed by content |
| `elements/cosmic` | 72×65 | normal | UNIT_UI | `element_icon_08.png` | renamed by content |
| `elements/dark` | 72×72 | normal | UNIT_UI | `element_icon_06.png` | renamed by content |
| `elements/earth` | 72×72 | normal | UNIT_UI | `element_icon_04.png` | renamed by content |
| `elements/fire` | 60×72 | normal | UNIT_UI | `role_icon_07.png` | renamed by content |
| `elements/ice` | 70×72 | normal | UNIT_UI | `element_icon_03.png` | renamed by content |
| `elements/light` | 71×72 | normal | UNIT_UI | `element_icon_05.png` | renamed by content |
| `elements/thunder` | 62×72 | normal | UNIT_UI | `element_icon_02.png` | renamed by content |
| `elements/water` | 72×71 | normal | UNIT_UI | `role_icon_08.png` | renamed by content |
| `elements/wind` | 72×70 | normal | UNIT_UI | `element_icon_01.png` | renamed by content |
| `hud/avatar_frame` | 150×149 | normal | HUD | `hud_player_avatar_frame.png` | renamed by content |
| `hud/banner_plate` | 300×54 | normal | HUD | `hud_top_banner_plate.png` | renamed by content |
| `hud/boss_fill` | 520×61 | normal | HUD | `hud_boss_hp_fill.png` | renamed by content |
| `hud/boss_frame` | 520×120 | normal | HUD | `hud_boss_hp_frame.png` | renamed by content |
| `hud/cur_gems` | 58×72 | normal | HUD | `hud_currency_gems.png` | renamed by content |
| `hud/cur_gold` | 70×72 | normal | HUD | `hud_currency_gold.png` | renamed by content |
| `hud/cur_stamina` | 62×72 | normal | HUD | `hud_currency_stamina.png` | renamed by content |
| `hud/exp_fill` | 260×33 | normal | HUD | `hud_exp_bar.png` | renamed by content |
| `hud/info_plate` | 320×109 | normal | HUD | `hud_player_info_plate.png` | renamed by content |
| `hud/level_badge` | 110×95 | normal | HUD | `hud_level_badge.png` | renamed by content |
| `hud/pill_plus` | 200×64 | normal | HUD | `hud_wave_indicator.png` | renamed by content |
| `hud/settings` | 79×80 | normal | HUD | `hud_settings_button.png` | renamed by content |
| `hud/stage_panel` | 320×149 | normal | HUD | `hud_stage_info_panel.png` | renamed by content |
| `icons/nav_achievements` | 93×128 | normal | HUD | `nav_icon_achievements.png` box [27, 361, 110, 152] | split from merged file |
| `icons/nav_arena` | 128×127 | normal | HUD | `nav_icon_mail.png` | renamed by content |
| `icons/nav_challenges` | 124×128 | normal | HUD | `nav_icon_quests.png` box [9, 181, 147, 152] | split from merged file |
| `icons/nav_collection` | 126×128 | normal | HUD | `nav_icon_achievements.png` box [8, 2, 147, 149] | split from merged file |
| `icons/nav_equipment` | 125×128 | normal | HUD | `nav_icon_arena.png` box [4, 364, 154, 158] | split from merged file |
| `icons/nav_events` | 128×125 | normal | HUD | `nav_icon_arena.png` box [2, 545, 156, 152] | split from merged file |
| `icons/nav_forge` | 121×128 | normal | HUD | `nav_icon_shop.png` box [2, 2, 149, 158] | split from merged file |
| `icons/nav_guild` | 125×128 | normal | HUD | `nav_icon_quests.png` box [1, 355, 161, 165] | split from merged file |
| `icons/nav_heroes` | 113×128 | normal | HUD | `nav_icon_arena.png` box [11, 2, 139, 157] | split from merged file |
| `icons/nav_inventory` | 119×128 | normal | HUD | `nav_icon_quests.png` box [11, 2, 142, 153] | split from merged file |
| `icons/nav_mail` | 128×107 | normal | HUD | `nav_icon_codex.png` | renamed by content |
| `icons/nav_pets` | 126×128 | normal | HUD | `nav_icon_arena.png` box [2, 181, 156, 159] | split from merged file |
| `icons/nav_quests` | 128×123 | normal | HUD | `nav_icon_heroes.png` | renamed by content |
| `icons/nav_raid` | 128×127 | normal | HUD | `nav_icon_achievements.png` box [1, 178, 162, 161] | split from merged file |
| `icons/nav_ranking` | 127×128 | normal | HUD | `nav_icon_events.png` | renamed by content |
| `icons/nav_rewards` | 120×128 | normal | HUD | `nav_icon_guild.png` | renamed by content |
| `icons/nav_settings` | 128×128 | normal | HUD | `nav_icon_shop.png` box [2, 185, 150, 150] | split from merged file |
| `icons/nav_shop` | 128×124 | normal | HUD | `nav_icon_summon.png` | renamed by content |
| `icons/nav_story` | 128×100 | normal | HUD | `nav_icon_inventory.png` | renamed by content |
| `icons/nav_summon` | 128×125 | normal | HUD | `nav_icon_battle.png` | renamed by content |
| `nav/dock_primary` | 640×91 | normal | HUD | `nav_dock_primary_bar.png` | renamed by content |
| `nav/dock_secondary` | 640×59 | normal | HUD | `nav_dock_secondary_tray.png` | renamed by content |
| `nav/panel_sq_l` | 160×159 | normal | HUD | `nav_panel_left_crest.png` | renamed by content |
| `nav/panel_sq_r` | 160×159 | normal | HUD | `nav_panel_right_crest.png` | renamed by content |
| `nav/rail` | 52×220 | normal | HUD | `nav_panel_vertical_rail.png` | renamed by content |
| `nav/seal_glow` | 159×160 | normal | HUD | `nav_panel_center_seal_b.png` | renamed by content |
| `nav/seal_gold` | 160×159 | normal | HUD | `nav_panel_center_seal_a.png` | renamed by content |
| `nav/tab_down` | 220×52 | normal | HUD | `nav_tab_bar_right.png` | renamed by content |
| `nav/tab_up` | 220×52 | normal | HUD | `nav_tab_bar_left.png` | renamed by content |
| `nav/toggle_gem` | 72×72 | normal | HUD | `nav_toggle_button.png` | renamed by content |
| `rarity/E` | 218×300 | normal | HUD | `rarity_frame_epic.png` | renamed by content |
| `rarity/L` | 204×300 | normal | HUD | `rarity_frame_legend.png` | renamed by content |
| `rarity/M` | 207×300 | normal | HUD | `rarity_frame_mystic.png` | renamed by content |
| `rarity/R` | 217×300 | normal | HUD | `rarity_frame_rare.png` | renamed by content |
| `rarity/S` | 210×300 | normal | HUD | `rarity_frame_secret.png` | renamed by content |
| `rarity/Z` | 206×300 | normal | HUD | `rarity_frame_zero.png` | renamed by content |
| `roles/archer` | 72×72 | normal | UNIT_UI | `role_icon_04.png` | renamed by content |
| `roles/assassin` | 72×66 | normal | UNIT_UI | `role_icon_03.png` | renamed by content |
| `roles/healer` | 72×70 | normal | UNIT_UI | `role_icon_06.png` | renamed by content |
| `roles/mage` | 69×72 | normal | UNIT_UI | `role_icon_05.png` | renamed by content |
| `roles/paladin` | 72×71 | normal | UNIT_UI | `element_icon_07.png` | renamed by content |
| `roles/tank` | 65×72 | normal | UNIT_UI | `role_icon_01.png` | renamed by content |
| `roles/warrior` | 71×72 | normal | UNIT_UI | `role_icon_02.png` | renamed by content |
| `status/accuracy_up` | 71×72 | normal | UNIT_UI | `status_attack_up.png` box [212, 5, 177, 179] | split from merged file |
| `status/armor_up` | 72×65 | normal | UNIT_UI | `status_attack_up.png` box [836, 223, 176, 160] | split from merged file |
| `status/atk_down` | 68×72 | normal | UNIT_UI | `status_attack_up.png` box [846, 636, 155, 165] | split from merged file |
| `status/atk_speed_up` | 72×72 | normal | UNIT_UI | `status_attack_up.png` box [638, 16, 160, 159] | split from merged file |
| `status/atk_up` | 71×72 | normal | UNIT_UI | `status_attack_up.png` box [0, 0, 184, 187] | split from merged file |
| `status/barrier` | 72×66 | normal | UNIT_UI | `status_attack_up.png` box [203, 213, 193, 176] | split from merged file |
| `status/bleed` | 71×72 | normal | UNIT_UI | `status_attack_up.png` box [427, 430, 161, 163] | split from merged file |
| `status/blessing` | 72×72 | normal | UNIT_UI | `status_attack_up.png` box [1043, 216, 177, 178] | split from merged file |
| `status/burn` | 61×72 | normal | UNIT_UI | `status_attack_up.png` box [9, 420, 164, 194] | split from merged file |
| `status/crit_up` | 71×72 | normal | UNIT_UI | `status_attack_up.png` box [419, 7, 174, 176] | split from merged file |
| `status/curse` | 69×72 | normal | UNIT_UI | `status_attack_up.png` box [1047, 424, 169, 177] | split from merged file |
| `status/def_down` | 66×72 | normal | UNIT_UI | `status_attack_up.png` box [647, 637, 149, 163] | split from merged file |
| `status/def_up` | 64×72 | normal | UNIT_UI | `status_attack_up.png` box [12, 212, 162, 183] | split from merged file |
| `status/energy_up` | 72×72 | normal | UNIT_UI | `status_attack_up.png` box [838, 8, 172, 173] | split from merged file |
| `status/freeze` | 67×72 | normal | UNIT_UI | `status_attack_up.png` box [625, 416, 174, 188] | split from merged file |
| `status/heal_up` | 72×67 | normal | UNIT_UI | `status_attack_up.png` box [627, 223, 178, 165] | split from merged file |
| `status/lifesteal` | 66×72 | normal | UNIT_UI | `status_attack_up.png` box [1051, 12, 164, 178] | split from merged file |
| `status/poison` | 67×72 | normal | UNIT_UI | `status_attack_up.png` box [219, 422, 160, 172] | split from merged file |
| `status/rage` | 72×71 | normal | UNIT_UI | `status_attack_up.png` box [1045, 634, 172, 170] | split from merged file |
| `status/regen` | 72×72 | normal | UNIT_UI | `status_attack_up.png` box [419, 212, 180, 180] | split from merged file |
| `status/shock` | 70×72 | normal | UNIT_UI | `status_attack_up.png` box [837, 422, 174, 178] | split from merged file |
| `status/silence` | 72×71 | normal | UNIT_UI | `status_attack_up.png` box [208, 627, 183, 181] | split from merged file |
| `status/slow` | 68×72 | normal | UNIT_UI | `status_attack_up.png` box [431, 636, 155, 165] | split from merged file |
| `status/stun` | 72×65 | normal | UNIT_UI | `status_attack_up.png` box [7, 642, 170, 154] | split from merged file |
| `vfx/boss_aura` | 200×150 | screen | VFX | `vfx_combat_guard_impact.png` box [5, 798, 290, 217] | split from merged file |
| `vfx/combo_plate` | 200×115 | screen | VFX | `vfx_combat_shield_absorb.png` | renamed by content |
| `vfx/critical_burst` | 199×200 | screen | VFX | `vfx_combat_super_critical_burst.png` box [26, 6, 204, 205] | split from merged file |
| `vfx/dodge_streak` | 200×154 | screen | VFX | `vfx_combat_healing_sparkle.png` | renamed by content |
| `vfx/elite_aura` | 200×154 | screen | VFX | `ui_combat_combo_background.png` | renamed by content |
| `vfx/guard_impact` | 200×189 | screen | VFX | `vfx_combat_guard_impact.png` box [38, 278, 225, 213] | split from merged file |
| `vfx/heal_sparkle` | 170×187 | screen | VFX | `vfx_combat_critical_burst.png` | renamed by content |
| `vfx/shield_absorb` | 200×198 | screen | VFX | `vfx_combat_super_critical_burst.png` box [3, 238, 252, 250] | split from merged file |
| `vfx/super_critical_burst` | 200×198 | screen | VFX | `vfx_combat_guard_impact.png` box [23, 5, 253, 250] | split from merged file |
| `vfx/target_lock` | 199×200 | screen | VFX | `vfx_combat_dodge_accent.png` | renamed by content |
| `vfx/ultimate_flash` | 196×200 | screen | VFX | `vfx_combat_guard_impact.png` box [13, 502, 273, 279] | split from merged file |
| `vfx/wave_sweep` | 200×88 | screen | VFX | `vfx_combat_ultimate_flash.png` | renamed by content |
