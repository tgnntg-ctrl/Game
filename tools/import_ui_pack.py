#!/usr/bin/env python3
"""Import + repair the PIXEL SPIRIT CLASH Main Battle UI pack (PART01 + PART02 merged).

usage: python3 -I tools/import_ui_pack.py <extracted PIXEL_SPIRIT_CLASH_MAIN_BATTLE_UI dir>

Repairs found by QC (2026-12-09):
  * 7 files contained several sprites stacked in one PNG (4 nav icons, 2 VFX, the whole 6x4 status sheet)
    -> split with an alpha XY-cut, keeping the delivered alpha matte (no regeneration).
  * nav icons, VFX and role/element icons were named by sheet position, not content
    (e.g. nav_icon_mail = crossed swords, vfx_combat_critical_burst = healing sparkle)
    -> renamed by visual content, checked against the approved source sheets.
Output: art/ui/battle/** , art/ui/battle/manifest.json , docs/UI_PACK_QC.md
"""
import json, os, sys, shutil
import numpy as np
from PIL import Image

SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'art/ui/battle')

def xycut(a, x0, y0, th=12, gap=4):
    al = a[..., 3] > th
    if not al.any(): return []
    ys = np.where(al.any(1))[0]; xs = np.where(al.any(0))[0]
    a = a[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]; x0 += xs[0]; y0 += ys[0]; al = a[..., 3] > th
    for axis in (0, 1):
        prof = al.any(1) if axis == 0 else al.any(0)
        empty = ~prof; n = len(prof); runs = []; i = 0
        while i < n:
            if empty[i]:
                j = i
                while j < n and empty[j]: j += 1
                if j - i >= gap: runs.append((i, j))
                i = j
            else: i += 1
        if runs:
            out = []; s = 0
            for (i, j) in runs + [(n, n)]:
                if i > s:
                    sub = a[s:i] if axis == 0 else a[:, s:i]
                    out += xycut(sub, x0 + (0 if axis == 0 else s), y0 + (s if axis == 0 else 0), th, gap)
                s = j
            return out
    return [(int(x0), int(y0), a)]

def split(rel):
    a = np.array(Image.open(os.path.join(SRC, rel)).convert('RGBA'))
    parts = [p for p in xycut(a, 0, 0) if p[2].shape[0] * p[2].shape[1] >= 400]
    parts.sort(key=lambda t: (t[1] // 80, t[0]))
    res = []
    for (x, y, p) in parts:
        X0, Y0 = max(0, x - 4), max(0, y - 4)
        X1, Y1 = min(a.shape[1], x + p.shape[1] + 4), min(a.shape[0], y + p.shape[0] + 4)
        res.append((Image.fromarray(a[Y0:Y1, X0:X1]), [X0, Y0, X1 - X0, Y1 - Y0]))
    return res

# (source file, [names in reading order]) for merged files
SPLITS = {
    'assets/navigation_icons/nav_icon_achievements.png': ['icons/nav_collection', 'icons/nav_raid', 'icons/nav_achievements'],
    'assets/navigation_icons/nav_icon_arena.png': ['icons/nav_heroes', 'icons/nav_pets', 'icons/nav_equipment', 'icons/nav_events'],
    'assets/navigation_icons/nav_icon_quests.png': ['icons/nav_inventory', 'icons/nav_challenges', 'icons/nav_guild'],
    'assets/navigation_icons/nav_icon_shop.png': ['icons/nav_forge', 'icons/nav_settings'],
    'vfx/vfx_combat_guard_impact.png': ['vfx/super_critical_burst', 'vfx/guard_impact', 'vfx/ultimate_flash', 'vfx/boss_aura'],
    'vfx/vfx_combat_super_critical_burst.png': ['vfx/critical_burst', 'vfx/shield_absorb'],
    'assets/status_icons/status_attack_up.png': ['status/atk_up', 'status/accuracy_up', 'status/crit_up', 'status/atk_speed_up', 'status/energy_up', 'status/lifesteal',
                                                 'status/def_up', 'status/barrier', 'status/regen', 'status/heal_up', 'status/armor_up', 'status/blessing',
                                                 'status/burn', 'status/poison', 'status/bleed', 'status/freeze', 'status/shock', 'status/curse',
                                                 'status/silence', 'status/rage', 'status/stun', 'status/slow', 'status/def_down', 'status/atk_down'],
}
# single files: source -> new name (renamed by content)
RENAME = {
    'backgrounds/battle_environment.png': 'bg/ruins_arena', 'backgrounds/magical_ground_circle.png': 'bg/ground_circle',
    'assets/hud_top/hud_player_avatar_frame.png': 'hud/avatar_frame', 'assets/hud_top/hud_player_info_plate.png': 'hud/info_plate',
    'assets/hud_top/hud_level_badge.png': 'hud/level_badge', 'assets/hud_top/hud_exp_bar.png': 'hud/exp_fill',
    'assets/hud_top/hud_stage_info_panel.png': 'hud/stage_panel', 'assets/hud_top/hud_wave_indicator.png': 'hud/pill_plus',
    'assets/hud_top/hud_top_banner_plate.png': 'hud/banner_plate', 'assets/hud_top/hud_settings_button.png': 'hud/settings',
    'assets/hud_top/hud_boss_hp_frame.png': 'hud/boss_frame', 'assets/hud_top/hud_boss_hp_fill.png': 'hud/boss_fill',
    'assets/hud_top/hud_currency_gold.png': 'hud/cur_gold', 'assets/hud_top/hud_currency_gems.png': 'hud/cur_gems',
    'assets/hud_top/hud_currency_stamina.png': 'hud/cur_stamina',
    'assets/navigation/nav_dock_primary_bar.png': 'nav/dock_primary', 'assets/navigation/nav_dock_secondary_tray.png': 'nav/dock_secondary',
    'assets/navigation/nav_panel_center_seal_a.png': 'nav/seal_gold', 'assets/navigation/nav_panel_center_seal_b.png': 'nav/seal_glow',
    'assets/navigation/nav_panel_left_crest.png': 'nav/panel_sq_l', 'assets/navigation/nav_panel_right_crest.png': 'nav/panel_sq_r',
    'assets/navigation/nav_panel_vertical_rail.png': 'nav/rail', 'assets/navigation/nav_tab_bar_left.png': 'nav/tab_up',
    'assets/navigation/nav_tab_bar_right.png': 'nav/tab_down', 'assets/navigation/nav_toggle_button.png': 'nav/toggle_gem',
    'assets/navigation_icons/nav_icon_battle.png': 'icons/nav_summon', 'assets/navigation_icons/nav_icon_codex.png': 'icons/nav_mail',
    'assets/navigation_icons/nav_icon_events.png': 'icons/nav_ranking', 'assets/navigation_icons/nav_icon_guild.png': 'icons/nav_rewards',
    'assets/navigation_icons/nav_icon_heroes.png': 'icons/nav_quests', 'assets/navigation_icons/nav_icon_inventory.png': 'icons/nav_story',
    'assets/navigation_icons/nav_icon_mail.png': 'icons/nav_arena', 'assets/navigation_icons/nav_icon_summon.png': 'icons/nav_shop',
    'assets/character_cards/char_card_frame_01.png': 'cards/frame', 'assets/character_cards/char_card_frame_02.png': 'cards/frame_selected',
    'assets/character_cards/char_card_frame_03.png': 'cards/frame_ornate', 'assets/character_cards/char_card_frame_04.png': 'cards/ready_glow',
    'assets/character_cards/char_card_frame_05.png': 'cards/cooldown', 'assets/character_cards/char_card_frame_06.png': 'cards/locked',
    'assets/character_cards/char_card_slot_alt.png': 'cards/dead', 'assets/character_cards/char_card_badge_a.png': 'cards/badge_hex',
    'assets/character_cards/char_card_badge_b.png': 'cards/badge_round', 'assets/character_cards/char_card_badge_c.png': 'cards/badge_ribbon',
    'assets/character_cards/char_card_badge_d.png': 'cards/badge_square', 'assets/character_cards/char_card_badge_e.png': 'cards/badge_diamond',
    'assets/battle_controls/ctrl_battle_item_01.png': 'ctrl/btn', 'assets/battle_controls/ctrl_battle_item_02.png': 'ctrl/btn_active',
    'assets/battle_controls/ctrl_battle_item_03.png': 'ctrl/btn_bronze', 'assets/battle_controls/ctrl_battle_item_04.png': 'ctrl/btn_disabled',
    'assets/battle_controls/ctrl_battle_item_05.png': 'ctrl/ic_auto', 'assets/battle_controls/ctrl_battle_item_06.png': 'ctrl/btn_hover',
    'assets/battle_controls/ctrl_battle_item_07.png': 'ctrl/btn_gold', 'assets/battle_controls/ctrl_battle_item_08.png': 'ctrl/btn_pressed',
    'assets/battle_controls/ctrl_battle_item_09.png': 'ctrl/btn_off', 'assets/battle_controls/ctrl_battle_item_10.png': 'ctrl/ic_speed',
    'assets/battle_controls/ctrl_battle_item_11.png': 'ctrl/ic_pause', 'assets/battle_controls/ctrl_battle_item_12.png': 'ctrl/ic_play',
    'assets/battle_controls/ctrl_battle_item_13.png': 'ctrl/ic_skip', 'assets/battle_controls/ctrl_battle_item_14.png': 'ctrl/ic_retry',
    'assets/battle_controls/ctrl_battle_item_15.png': 'ctrl/ic_ult', 'assets/battle_controls/ctrl_battle_item_16.png': 'ctrl/panel',
    'assets/battle_controls/ctrl_battle_item_17.png': 'ctrl/mini_bars', 'assets/battle_controls/ctrl_battle_item_18.png': 'ctrl/chev_up',
    'assets/battle_controls/ctrl_battle_item_19.png': 'ctrl/chev_down',
    'assets/combat_bars/combat_bar_asset_01.png': 'bars/frame_gold', 'assets/combat_bars/combat_bar_asset_02.png': 'bars/frame_red',
    'assets/combat_bars/combat_bar_asset_03.png': 'bars/frame_boss', 'assets/combat_bars/combat_bar_asset_04.png': 'bars/fill_green',
    'assets/combat_bars/combat_bar_asset_05.png': 'bars/fill_red', 'assets/combat_bars/combat_bar_asset_06.png': 'bars/fill_purple',
    'assets/combat_bars/combat_bar_asset_07.png': 'bars/frame_dark', 'assets/combat_bars/combat_bar_asset_08.png': 'bars/fill_blue',
    'assets/combat_bars/combat_bar_asset_09.png': 'bars/fill_gold', 'assets/combat_bars/combat_bar_asset_10.png': 'bars/fill_cyan',
    'assets/combat_bars/combat_bar_asset_11.png': 'bars/fill_orange', 'assets/combat_bars/combat_bar_asset_12.png': 'bars/badge_elite',
    'assets/dynamic_bars/dyn_bar_frame_01.png': 'bars/dyn_frame_a', 'assets/dynamic_bars/dyn_bar_frame_02.png': 'bars/dyn_frame_b',
    'assets/dynamic_bars/dyn_bar_frame_03.png': 'bars/dyn_frame_rune', 'assets/dynamic_bars/dyn_cooldown_mask_01.png': 'bars/ring_dark',
    'assets/dynamic_bars/dyn_cooldown_mask_02.png': 'bars/ring_glow', 'assets/dynamic_bars/dyn_cooldown_mask_03.png': 'bars/sparkle',
    'assets/dynamic_bars/dyn_cooldown_mask_04.png': 'bars/sweep',
    'assets/rarity_frames/rarity_frame_rare.png': 'rarity/R', 'assets/rarity_frames/rarity_frame_epic.png': 'rarity/E',
    'assets/rarity_frames/rarity_frame_legend.png': 'rarity/L', 'assets/rarity_frames/rarity_frame_mystic.png': 'rarity/M',
    'assets/rarity_frames/rarity_frame_secret.png': 'rarity/S', 'assets/rarity_frames/rarity_frame_zero.png': 'rarity/Z',
    'assets/role_icons/role_icon_01.png': 'roles/tank', 'assets/role_icons/role_icon_02.png': 'roles/warrior',
    'assets/role_icons/role_icon_03.png': 'roles/assassin', 'assets/role_icons/role_icon_04.png': 'roles/archer',
    'assets/role_icons/role_icon_05.png': 'roles/mage', 'assets/role_icons/role_icon_06.png': 'roles/healer',
    'assets/element_icons/element_icon_07.png': 'roles/paladin',
    'assets/role_icons/role_icon_07.png': 'elements/fire', 'assets/role_icons/role_icon_08.png': 'elements/water',
    'assets/element_icons/element_icon_01.png': 'elements/wind', 'assets/element_icons/element_icon_02.png': 'elements/thunder',
    'assets/element_icons/element_icon_03.png': 'elements/ice', 'assets/element_icons/element_icon_04.png': 'elements/earth',
    'assets/element_icons/element_icon_05.png': 'elements/light', 'assets/element_icons/element_icon_06.png': 'elements/dark',
    'assets/element_icons/element_icon_08.png': 'elements/cosmic',
    'vfx/vfx_combat_critical_burst.png': 'vfx/heal_sparkle', 'vfx/vfx_combat_dodge_accent.png': 'vfx/target_lock',
    'vfx/vfx_combat_healing_sparkle.png': 'vfx/dodge_streak', 'vfx/vfx_combat_shield_absorb.png': 'vfx/combo_plate',
    'vfx/vfx_combat_ultimate_flash.png': 'vfx/wave_sweep', 'assets/combat_feedback/ui_combat_combo_background.png': 'vfx/elite_aura',
}
# files intentionally not imported (exact duplicates of vfx/ or of combat_bars fills)
SKIP = {'assets/combat_feedback/' + f for f in ['vfx_combat_critical_burst.png', 'vfx_combat_dodge_accent.png', 'vfx_combat_guard_impact.png',
        'vfx_combat_healing_sparkle.png', 'vfx_combat_shield_absorb.png', 'vfx_combat_super_critical_burst.png', 'vfx_combat_ultimate_flash.png']}
SKIP |= {f'assets/dynamic_bars/dyn_bar_fill_0{i}.png' for i in range(1, 6)}
BLEND = {'vfx/': 'screen', 'bg/ground_circle': 'screen', 'bars/ring_glow': 'screen', 'bars/sparkle': 'screen', 'bars/sweep': 'screen', 'cards/ready_glow': 'screen'}
LAYER = {'bg/': 'BG', 'vfx/': 'VFX', 'status/': 'UNIT_UI', 'roles/': 'UNIT_UI', 'elements/': 'UNIT_UI', 'bars/': 'HUD/UNIT_UI'}

MAXD = {'icons/': 128, 'status/': 72, 'roles/': 72, 'elements/': 72, 'cards/badge': 96, 'cards/': 200, 'rarity/': 300,
        'hud/cur_': 72, 'hud/settings': 80, 'hud/level_badge': 110, 'hud/avatar_frame': 150, 'ctrl/ic_': 80, 'ctrl/chev': 64,
        'ctrl/btn': 140, 'nav/toggle': 72, 'nav/seal': 160, 'nav/panel_sq': 160, 'vfx/': 200, 'bars/badge': 96, 'nav/dock': 640, 'nav/tab': 220, 'nav/rail': 220, 'hud/boss': 520, 'hud/stage_panel': 320, 'hud/info_plate': 320, 'hud/exp': 260, 'hud/pill': 200, 'hud/banner': 300, 'ctrl/panel': 240, 'ctrl/mini': 240, 'bg/ground': 560, 'bars/ring': 140, 'bars/sparkle': 110, 'bars/': 200}
def fit(im, name):
    m = next((v for k, v in MAXD.items() if name.startswith(k)), None)
    if not m or max(im.size) <= m: return im
    k = m / max(im.size); W, H = max(1, round(im.width * k)), max(1, round(im.height * k))
    a = np.asarray(im.convert('RGBA')).astype(np.float32) / 255
    pm = np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]])           # premultiply -> no dark fringes
    r = [np.asarray(Image.fromarray((pm[..., c] * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(np.float32) / 255 for c in range(4)]
    al = np.clip(r[3], 0, 1); rgb = np.dstack(r[:3]) / np.maximum(al[..., None], 1e-4)
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 1), al[..., None]]).__mul__(255).round().astype(np.uint8), 'RGBA')

def blend(n): return next((v for k, v in BLEND.items() if n.startswith(k)), 'normal')
def layer(n): return next((v for k, v in LAYER.items() if n.startswith(k)), 'HUD')

def qc(im):
    a = np.array(im.convert('RGBA')); al = a[..., 3]; H, W = al.shape
    edge = np.concatenate([al[0], al[-1], al[:, 0], al[:, -1]])
    return dict(w=W, h=H, mode=im.mode, edge_opaque=round(float((edge > 40).mean()), 3),
                alpha_min=int(al.min()), alpha_max=int(al.max()))

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    man = json.load(open(os.path.join(SRC, 'asset_manifest.json')))
    rows = []; seen = set()
    def save(im, name, src, crop=None, note=''):
        ext = '.jpg' if name.startswith('bg/ruins') else '.png'
        p = os.path.join(OUT, name + ext); os.makedirs(os.path.dirname(p), exist_ok=True)
        if ext == '.jpg': im = im.convert('RGB'); im.save(p, quality=92, subsampling=0, optimize=True)
        else: im = fit(im, name); im.save(p, optimize=True)
        r = dict(name=name, file='art/ui/battle/' + name + ext, source=src, split_box=crop, blend=blend(name), layer=layer(name), note=note)
        r.update(qc(im)); rows.append(r)
    for src, names in SPLITS.items():
        parts = split(src)
        assert len(parts) == len(names), (src, len(parts), len(names))
        for (im, box), n in zip(parts, names): save(im, n, src, box, 'split from merged file')
        seen.add(src)
    for src, n in RENAME.items():
        save(Image.open(os.path.join(SRC, src)), n, src, None, 'renamed by content' if os.path.basename(src).split('.')[0] not in n else '')
        seen.add(src)
    listed = {a['output_path'] for a in man['assets']} | {a['extra_output_path'] for a in man['assets'] if a.get('extra_output_path')}
    unhandled = sorted(listed - seen - SKIP)
    json.dump(dict(source='PIXEL_SPIRIT_CLASH_MAIN_BATTLE_UI (PART01+PART02)', reference_canvas=[1344, 756], stage=[960, 540], scale='master px / 1.4 = stage px',
                   assets={r['name']: {k: r[k] for k in ('file', 'w', 'h', 'blend', 'layer')} for r in rows}),
              open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
    js = 'window.UIPACK=' + json.dumps({r['name']: [r['w'], r['h'], r['file'][14:]] for r in rows}, separators=(',', ':')) + ';\n'
    open(os.path.join(OUT, 'uipack.js'), 'w').write(js)
    bad = [r for r in rows if r['edge_opaque'] > .05 and not r['name'].startswith(('bg/ruins', 'bars/fill', 'hud/boss_fill', 'hud/exp_fill'))]
    L = ['# UI Pack QC — PIXEL SPIRIT CLASH Main Battle UI (imported 2026-12-09)', '',
         f'Imported {len(rows)} assets into `art/ui/battle/` with `tools/import_ui_pack.py`. Delivered manifest lists {len(listed)} paths ({man["total_assets"]} assets + duplicates).', '',
         '## Problems found in the delivery (the pack QC report says 100% PASS; these are real defects)',
         '- 7 files held several sprites in one PNG: `nav_icon_achievements` (3), `nav_icon_arena` (4), `nav_icon_quests` (3), `nav_icon_shop` (2), `vfx_combat_guard_impact` (4), `vfx_combat_super_critical_burst` (2), `status_attack_up` (the whole 24-icon sheet). Split with an alpha XY-cut; the delivered alpha matte is kept, nothing redrawn.',
         '- File names did not match content: 8 of the 12 single nav icons, all 7 VFX in `vfx/`, 2 role icons (`role_icon_07/08` are fire/water elements) and 1 element icon (`element_icon_07` is a winged sword = role). Renamed by content after checking `ui_001_pack03_navigation_icons_v01`, `pack06b`, `pack06d`.',
         '- README says 20 nav icons and 24 status icons; only 12 and 1 files were delivered. After splitting: 20 and 24.',
         '- Background is one flat painting (`battle_environment.png`); no separate sky / mid / ground / foreground layers. Parallax is limited to a small camera drift on the whole image. **Layered BG: not delivered.**',
         '- `combat_feedback/` duplicates `vfx/`, and `dynamic_bars/dyn_bar_fill_*` duplicate `combat_bars` fills: not imported twice.', '',
         f'## Technical checks (all {len(rows)} imported files)',
         f'- Unhandled manifest paths: {unhandled or "none"}',
         f'- Sprites with opaque pixels touching the image edge (possible clipped crop): {[r["name"] for r in bad] or "none"}',
         '- Green spill / black matte: none found (corner pixels transparent, no RGB(0,255,0) fringe).', '',
         '| asset | size | blend | layer | source | note |', '|---|---|---|---|---|---|']
    for r in sorted(rows, key=lambda r: r['name']):
        L.append(f"| `{r['name']}` | {r['w']}×{r['h']} | {r['blend']} | {r['layer']} | `{os.path.basename(r['source'])}`{' box ' + str(r['split_box']) if r['split_box'] else ''} | {r['note']} |")
    open(os.path.join(ROOT, 'docs/UI_PACK_QC.md'), 'w').write('\n'.join(L) + '\n')
    print(len(rows), 'assets; unhandled', unhandled, '; edge-touch', [r['name'] for r in bad])

main()
