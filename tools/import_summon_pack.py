#!/usr/bin/env python3 -I
"""Import + repair PIXEL_SPIRIT_CLASH_UI_002_SUMMON (PART_01) -> art/ui/sum/ + uisum.js + docs/UI_SUMMON_QC.md.
Usage: python3 -I tools/import_summon_pack.py <extracted dir>
Repairs (see docs/UI_SUMMON_QC.md): the 20 PACK 07D assets listed in the manifest were NOT exported -> cropped from the
07D sheet (reading order by row band); the file named 'visual_master' is really the PACK 07A window-component sheet -> split into
14 windows parts; the file named 'pack07a' is a summon-circle background."""
import json, os, sys, shutil
import numpy as np
from PIL import Image
SRC = sys.argv[1]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, 'art/ui/sum')
src = open(os.path.join(ROOT, 'tools/import_ui_pack.py')).read()
start = src.index('def xycut'); end = src.index('# (source file')
exec(src[start:end].replace('SRC', 'SRC'))     # xycut + split (use SRC)

def bands(parts, rows):
    out = []
    for (x, y, p) in parts:
        cy = y + p.shape[0] / 2; r = min(range(len(rows)), key=lambda i: abs(rows[i] - cy)); out.append((r, x, y, p))
    out.sort(key=lambda t: (t[0], t[1])); return [(x, y, p) for (_, x, y, p) in out]

def parts_of(rel, rows):
    a = np.array(Image.open(os.path.join(SRC, rel)).convert('RGBA'))
    parts = [p for p in xycut(a, 0, 0) if p[2].shape[0] * p[2].shape[1] >= 400]
    res = []
    for (x, y, p) in bands(parts, rows):
        X0, Y0 = max(0, x - 3), max(0, y - 3); X1, Y1 = min(a.shape[1], x + p.shape[1] + 3), min(a.shape[0], y + p.shape[0] + 3)
        res.append((Image.fromarray(a[Y0:Y1, X0:X1]), [X0, Y0, X1 - X0, Y1 - Y0]))
    return res

def qc(im):
    al = np.array(im.convert('RGBA'))[..., 3]; edge = np.concatenate([al[0], al[-1], al[:, 0], al[:, -1]])
    return dict(w=im.width, h=im.height, edge_opaque=round(float((edge > 40).mean()), 3), alpha_min=int(al.min()), alpha_max=int(al.max()), trans_pct=round(float((al < 8).mean()) * 100))

D07 = ['pity/frame', 'pity/fill_legend', 'pity/fill_mystic', 'pity/fill_secret', 'pity/fill_zero',
       'boost/card', 'boost/card_active', 'boost/ic_clover', 'boost/ic_shiny', 'boost/ic_clock',
       'sum/countdown', 'sum/ic_info', 'sum/ic_history', 'badge/guaranteed_wings', 'sum/ic_rate_up',
       'fx/pity_complete', 'fx/pity_shine', 'fx/milestone', 'fx/spark_burst', 'fx/cosmic']
WIN = ['win/frame_hollow_l', 'win/panel_l', 'win/header', 'win/close', 'win/panel_inset', 'win/close_b', 'win/div_v',
       'win/frame_hollow_wide', 'win/panel_tall', 'win/div_h', 'win/tooltip', 'win/bar_track', 'win/btn_history', 'win/btn_rates']
COPY = {  # existing, correctly cut exports -> short names
 'shared/buttons/btn_summon_blue_x1': 'btn/x1', 'shared/buttons/btn_summon_orange_x10': 'btn/x10', 'shared/buttons/btn_summon_purple_x50': 'btn/x50',
 'shared/buttons/btn_action_secondary_navy': 'btn/navy', 'shared/buttons/btn_action_disabled_gray': 'btn/gray',
 'shared/controls/ctrl_checkbox_unchecked': 'ctl/cb_off', 'shared/controls/ctrl_checkbox_checked': 'ctl/cb_on', 'shared/controls/ctrl_checkbox_disabled': 'ctl/cb_dis',
 'shared/controls/ctrl_toggle_off': 'ctl/tg_off', 'shared/controls/ctrl_toggle_on': 'ctl/tg_on', 'shared/controls/ctrl_dropdown_frame': 'ctl/dd',
 'shared/icons/icon_dropdown_arrow': 'ic/chev', 'shared/icons/icon_auto_summon_loop': 'ic/auto', 'shared/icons/icon_skip_animation': 'ic/skip', 'shared/icons/ui_accent_notification_dot': 'ic/dot',
 'shared/effects/fx_btn_outline_glow_cyan': 'fx/glow_cyan', 'shared/effects/fx_btn_outline_glow_orange': 'fx/glow_orange', 'shared/effects/fx_btn_outline_glow_purple': 'fx/glow_purple',
 'shared/effects/fx_btn_hover_highlight': 'fx/hover', 'shared/effects/fx_btn_diagonal_shine': 'fx/shine', 'shared/effects/fx_diagonal_glossy_shine': 'fx/shine2', 'shared/effects/fx_small_sparkling_star': 'fx/star',
 'summon/badges/badge_base_event_red': 'badge/red', 'summon/badges/badge_base_limited_orange': 'badge/orange', 'summon/badges/badge_base_new_cyan': 'badge/cyan', 'summon/badges/badge_base_rate_up_purple': 'badge/purple', 'summon/badges/badge_guaranteed_reward_base': 'badge/reward',
 'summon/tabs/tab_banner_global_base': 'tab/global', 'summon/tabs/tab_banner_selection_base': 'tab/selection', 'summon/tabs/tab_banner_limited_base': 'tab/limited', 'summon/tabs/tab_banner_zero_gate_base': 'tab/zero',
 'summon/tabs/tab_state_selected_glow': 'tab/sel_glow', 'summon/tabs/tab_state_hover_overlay': 'tab/hover', 'summon/tabs/tab_state_pressed_overlay': 'tab/pressed', 'summon/tabs/tab_state_disabled_overlay': 'tab/disabled',
 'summon/tabs/ui_accent_selected_tab_indicator': 'tab/indicator'}

def main():
    shutil.rmtree(OUT, ignore_errors=True); rep = {}; pack = {}
    def save(im, name, origin):
        p = os.path.join(OUT, name + '.png'); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, optimize=True)
        rep[name] = dict(origin=origin, **qc(im)); pack[name] = [im.width, im.height, 'art/ui/sum/' + name + '.png']
    A = os.path.join(SRC, 'assets/ui')
    for k, v in COPY.items(): save(Image.open(os.path.join(A, k + '.png')).convert('RGBA'), v, 'export:' + k)
    p07d = parts_of('assets/ui/summon/sheets/ui_002_pack07d_pity_boost_v01.png', [110, 335, 560, 785]); assert len(p07d) == 20, len(p07d)
    for (im, box), n in zip(p07d, D07): save(im, n, '07D sheet crop %s' % box)
    # window sheet: explicit position map (reading order is ambiguous)
    a = np.array(Image.open(os.path.join(SRC, 'assets/ui/summon/masters/psc_ui_002_summon_visual_master_v02.png')).convert('RGBA'))
    raw = [p for p in xycut(a, 0, 0) if p[2].shape[0] * p[2].shape[1] >= 400]; assert len(raw) == 14, len(raw)
    byxy = {(x // 40, y // 40): (x, y, p) for (x, y, p) in raw}
    pos = {'win/frame_hollow_l': (34, 34), 'win/panel_l': (449, 34), 'win/header': (861, 34), 'win/close': (1240, 34), 'win/panel_inset': (863, 133),
           'win/close_b': (1240, 123), 'win/div_v': (1260, 218), 'win/frame_hollow_wide': (34, 411), 'win/panel_tall': (645, 411), 'win/div_h': (864, 450),
           'win/tooltip': (863, 535), 'win/bar_track': (1086, 557), 'win/btn_history': (1086, 652), 'win/btn_rates': (1204, 652)}
    sel = []
    for n in WIN:
        px, py = pos[n]; m = min(raw, key=lambda t: abs(t[0] - px) + abs(t[1] - py)); assert abs(m[0] - px) + abs(m[1] - py) < 12, n; sel.append(m)
    for (x, y, p), n in zip(sel, WIN):
        X0, Y0 = max(0, x - 3), max(0, y - 3); X1, Y1 = min(a.shape[1], x + p.shape[1] + 3), min(a.shape[0], y + p.shape[0] + 3)
        save(Image.fromarray(a[Y0:Y1, X0:X1]), n, 'window sheet (file named visual_master) crop %s' % [X0, Y0, X1 - X0, Y1 - Y0])
    c = parts_of('assets/ui/summon/sheets/ui_002_pack07a_window_components_v01.png', [466]); assert len(c) == 1
    save(c[0][0], 'bg/circle', 'file named pack07a (really a summon-circle background)')
    os.makedirs(OUT, exist_ok=True)
    json.dump(rep, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
    open(os.path.join(OUT, 'uisum.js'), 'w').write('window.UISUM=' + json.dumps(pack, separators=(',', ':')) + ';\n')
    bad = [k for k, v in rep.items() if v['edge_opaque'] > 0.5]
    print(len(rep), 'assets; high edge-opaque (informational):', bad)
main()
