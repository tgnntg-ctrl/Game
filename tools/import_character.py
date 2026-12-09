#!/usr/bin/env python3
"""Character ZIP importer (V7 production packages, benchmark: 001 Brikk).

usage (repo root):  python3 -I tools/import_character.py <package.zip> [--id brikk] [--height 88] [--element ice] [--role tank]

What it does (docs/ASSET_PIPELINE.md, spec 06 + 07):
  1. unzip into raw/<id>/ (read-only copy of the delivery; never modified afterwards)
  2. verify every manifest entry: file exists, byte size, sha256 prefix, width/height, frame count fits the sheet
  3. per category
       character_sprite_animation / master : #00FF00 key by border flood fill (enclosed key regions reported),
            1-px ring despill, frame cells (exact or equal-fractional), cross-frame isolation check,
            per-sheet scale normalisation against the idle sheet (feet span + height), area downscale to game
            pixel density, hard alpha (crisp pixel edges), ground pivot = feet centre of frame 0 / foot line
       combat_vfx (green)  : soft key from greenness + despill (effects contain no green by spec), area downscale,
            straight alpha, blend = additive
       status_vfx_barrier (black) : brightness -> alpha, un-premultiplied colour, blend = additive, scaled to
            enclose the character
       anime_character_portrait (RGBA) : linear-filter UI art: profile, face crop, cut-in bust, summon art
  4. writes art/<id>/: strips, forms.json, pack.json (combat kit + motion), import_report.json/.md
  5. technical QC of every produced strip (tools/asset_pipeline.qc_strip) and visual QC sheets on 5 backgrounds
Nothing is written into raw/ after step 1 and no existing approved file is overwritten without --force.
"""
import sys, os, json, zipfile, hashlib, shutil
import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asset_pipeline as AP

ROOT = AP.ROOT


def opt(name, default=None):
    a = sys.argv
    return a[a.index('--' + name) + 1] if '--' + name in a else default


# ------------------------------------------------------------------ keying
def key_green_hard(rgb, palette_green=False):
    """sprites: background = border-connected key-coloured region (never all green pixels)."""
    rgba = np.dstack([rgb, np.full(rgb.shape[:2], 255)]).astype(np.int32)
    out, rep = AP.remove_key(rgba, 'green', tol=120, strict=45, palette_green=palette_green)
    return out, rep


def key_green_soft(rgb):
    """VFX on green: alpha from greenness (effects are cyan/white per spec, no green content), despill."""
    a = rgb.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gn = g - np.maximum(r, b)
    al = np.clip((170 - gn) / 130, 0, 1)
    g2 = np.where(gn > 0, np.maximum(r, b), g)
    out = np.dstack([r, g2, b, al * 255]); out[al < .04] = 0
    return out.clip(0, 255).astype(np.int32), {'mode': 'soft_green', 'opaque_px': int((al > .5).sum())}


# ------------------------------------------------------------------ cells
def cells(W, H, n):
    """equal cells; fractional widths use rounded edges (reported)."""
    e = [round(k * W / n) for k in range(n + 1)]
    return [(e[k], 0, e[k + 1] - e[k], H) for k in range(n)], (W % n != 0)


def area_resize(rgba, w, h):
    """premultiplied area downscale (no dark fringes), back to straight alpha."""
    a = rgba.astype(np.float32); al = a[..., 3:4] / 255.0
    pm = np.dstack([a[..., :3] * al, a[..., 3:4]])
    chans = [np.array(Image.fromarray(pm[..., i]).resize((w, h), Image.BOX)) for i in range(4)]
    pm2 = np.dstack(chans); al2 = pm2[..., 3:4] / 255.0
    rgb = np.where(al2 > 0, pm2[..., :3] / np.maximum(al2, 1e-4), 0)
    return np.dstack([rgb, pm2[..., 3:4]]).clip(0, 255)


def harden(f, thr=128):
    f = f.copy(); f[..., 3] = np.where(f[..., 3] >= thr, 255, 0); f[f[..., 3] == 0] = 0
    return f


def body_metrics(op):
    """height, feet span, feet centre x, foot y of the main body."""
    mb = AP.main_body(op)
    ys, xs = np.where(mb)
    foot = ys.max(); bx = np.where(mb[max(0, foot - 15):foot + 1].any(0))[0]
    return {'top': int(ys.min()), 'foot': int(foot), 'h': int(foot - ys.min()), 'fx0': int(bx.min()), 'fx1': int(bx.max()),
            'fcx': (bx.min() + bx.max()) / 2.0, 'feet': int(bx.max() - bx.min())}


# ------------------------------------------------------------------ main
def main():
    zp = sys.argv[1]
    cid = opt('id'); target_h = float(opt('height', 88)); force = '--force' in sys.argv
    z = zipfile.ZipFile(zp)
    bad = z.testzip()
    M = json.loads(z.read('ASSET_MANIFEST.json')); SPEC = json.loads(z.read('CHARACTER_SPEC.json'))
    cid = cid or M['character_name'].lower()
    raw = os.path.join(ROOT, 'raw', cid); out = os.path.join(ROOT, 'art', cid)
    if os.path.exists(out) and os.listdir(out) and not force:
        sys.exit(f'art/{cid} exists; re-import with --force (raw delivery is kept separately)')
    os.makedirs(raw, exist_ok=True); os.makedirs(out, exist_ok=True)
    rawzip = os.path.join(raw, os.path.basename(zp).split('-', 1)[-1] if '-' in os.path.basename(zp) else os.path.basename(zp))
    if not os.path.exists(rawzip): shutil.copyfile(zp, rawzip)
    for n in z.namelist():
        dst = os.path.join(raw, n)
        if n.endswith('/') or os.path.exists(dst): continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as fo: fo.write(z.read(n))
    rep = {'package': os.path.basename(rawzip), 'zip_integrity': 'PASS' if bad is None else f'FAIL {bad}', 'character': cid,
           'target_height_px': target_h, 'assets': {}, 'checks': {}}

    # ---- 2. verify manifest
    A = {a['asset_id']: a for a in M['assets']}
    for aid, a in A.items():
        p = os.path.join(raw, a['filename']); r = {}
        if not os.path.exists(p): r['exists'] = 'FAIL'; rep['assets'][aid] = r; continue
        b = open(p, 'rb').read(); im = Image.open(p)
        r['exists'] = 'PASS'
        r['bytes'] = 'PASS' if len(b) == a['file_size_bytes'] else f'FAIL {len(b)}'
        r['sha256'] = 'PASS' if hashlib.sha256(b).hexdigest().startswith(a['sha256']) else 'FAIL'
        r['dimensions'] = 'PASS' if list(im.size) == [a['width'], a['height']] else f'FAIL {im.size}'
        fw = a['width'] / a['frames']
        r['frame_grid'] = 'PASS' if fw == int(fw) else f'NOTE frames {a["frames"]} -> {fw:.2f}px cells (fractional, rounded edges)'
        r['mode'] = im.mode
        rep['assets'][aid] = r

    def load(aid): return np.array(Image.open(os.path.join(raw, A[aid]['filename'])).convert('RGBA')).astype(np.int32)

    def find(cat, word=None):
        for aid, a in A.items():
            if a['category'] == cat and (word is None or word in aid): return aid

    # spec palette: does the character itself contain green? (then enclosed green is never removed)
    def is_green(h): h = h.lstrip('#'); r, g, b = int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16); return g - max(r, b) > 60
    PG = any(is_green(v) for v in SPEC['visual_identity']['palette'].values())
    rep['palette_has_green'] = PG
    # ---- 3a. sprites
    anims = {}; strips = {}
    seq = [('idle', find('character_sprite_animation', 'idle')), ('attack', find('character_sprite_animation', 'attack')),
           ('skill', find('character_sprite_animation', 'skill')), ('ult', find('character_sprite_animation', 'ultimate'))]
    keyed = {}
    for role, aid in seq:
        a = A[aid]; rgba = load(aid)
        bgk, ev = AP.detect_bg(rgba)
        if bgk != 'green': raise SystemExit(f'{aid}: expected green background, found {bgk} {ev}')
        k, kr = key_green_hard(rgba[..., :3], PG)
        k, cr = AP.alpha_cleanup(k, 'sprite')
        cl, frac = cells(a['width'], a['height'], a['frames'])
        try:
            AP.check_isolation({'id': aid}, k[..., 3] > 0, cl); iso = 'PASS'
        except AP.Reject as e:
            iso = 'FAIL ' + e.why
        fr = [k[y:y + h, x:x + w] for x, y, w, h in cl]
        mets = [body_metrics(f[..., 3] > 0) for f in fr]
        keyed[role] = (aid, a, fr, mets)
        rep['assets'][aid].update({'background': 'green (border flood fill)', 'bg_removal': kr, 'alpha_cleanup': cr, 'frame_isolation': iso,
                                   'metrics_frame0': mets[0]})
    ref = keyed['idle'][3][0]
    D = target_h / ref['h']                       # game pixel density from the idle standing height
    rep['density'] = {'reference': 'idle frame 0', 'ref_height_src_px': ref['h'], 'scale': round(D, 5)}
    for role, (aid, a, fr, mets) in keyed.items():
        m0 = mets[0]
        corr = ((ref['h'] / m0['h']) + (ref['feet'] / m0['feet'])) / 2  # sheet drawn at a different size?
        corr = 1.0 if abs(corr - 1) < .03 else corr
        s = D * corr
        cw, ch = fr[0].shape[1], fr[0].shape[0]
        W2, H2 = max(1, round(cw * s)), max(1, round(ch * s))
        small = [harden(area_resize(f, W2, H2)).astype(np.uint8) for f in fr]
        ax, ay = int(round(m0['fcx'] * W2 / cw)), int(round(m0['foot'] * H2 / ch))
        # common canvas per anim with 6px margin, pivot kept
        strip = np.concatenate(small, 1)
        name = f'base_{role}.png'
        Image.fromarray(strip, 'RGBA').save(os.path.join(out, name), optimize=True)
        fps = round(1000 / a['duration'], 3)
        meta = {'src': name, 'fw': W2, 'fh': H2, 'ax': ax, 'ay': ay, 'frames': a['frames'], 'fps': fps, 'loop': bool(a['loop'])}
        if role == 'attack': meta['impact'] = 1
        if role in ('skill', 'ult'): meta['impact'] = 2
        anims[role] = meta
        rep['assets'][aid].update({'scale_correction': round(corr, 4), 'final_scale': round(s, 5), 'out': f'art/{cid}/{name}', 'meta': meta})
    # ---- 3b. green VFX
    vfx = {}
    for word, key, anchor in (('attack', 'hit', 'center'), ('skill', 'skill', 'ground'), ('ultimate', 'ult', 'ground')):
        aid = find('combat_vfx', word); a = A[aid]; rgba = load(aid)
        k, kr = key_green_soft(rgba[..., :3])
        cl, frac = cells(a['width'], a['height'], a['frames'])
        try:
            AP.check_isolation({'id': aid}, k[..., 3] > 40, cl); iso = 'PASS'
        except AP.Reject as e:
            iso = 'FAIL ' + e.why
        fr = [k[y:y + h, x:x + w] for x, y, w, h in cl]
        cw = max(f.shape[1] for f in fr)
        fr = [np.pad(f, ((0, 0), (0, cw - f.shape[1]), (0, 0))) for f in fr]
        W2, H2 = max(1, round(cw * D)), max(1, round(a['height'] * D))
        small = [area_resize(f, W2, H2) for f in fr]
        for f in small: f[f[..., 3] < 10] = 0
        small = [f.astype(np.uint8) for f in small]
        if anchor == 'ground':
            lows = [np.where(f[..., 3] > 60)[0].max() for f in small if (f[..., 3] > 60).any()]
            ay = int(np.percentile(lows, 75)) if lows else H2 - 1
        else:
            ay = H2 // 2
        name = f'base_vfx_{key}.png'
        Image.fromarray(np.concatenate(small, 1), 'RGBA').save(os.path.join(out, name), optimize=True)
        vfx[key] = {'src': name, 'fw': W2, 'fh': H2, 'ax': W2 // 2, 'ay': ay, 'frames': a['frames'], 'fps': round(1000 / a['duration'], 3), 'blend': 'normal', 'anchor': a['anchor']}
        rep['assets'][aid].update({'background': 'green (soft key + despill)', 'bg_removal': kr, 'frame_isolation': iso, 'fractional_cells': frac, 'out': f'art/{cid}/{name}', 'meta': vfx[key]})
    # ---- 3c. black additive barrier
    aid = find('status_vfx_barrier'); a = A[aid]; rgba = load(aid)
    k, kr = AP.remove_black(rgba)
    cl, frac = cells(a['width'], a['height'], a['frames'])
    try:
        AP.check_isolation({'id': aid}, k[..., 3] > 40, cl); iso = 'PASS'
    except AP.Reject as e:
        iso = 'FAIL ' + e.why
    fr = [k[y:y + h, x:x + w] for x, y, w, h in cl]; cw = max(f.shape[1] for f in fr)
    fr = [np.pad(f, ((0, 0), (0, cw - f.shape[1]), (0, 0))) for f in fr]
    op = fr[0][..., 3] > 60; ys, xs = np.where(op); eh = ys.max() - ys.min()
    sb = (target_h * 1.3) / eh                       # barrier encloses the character with headroom
    W2, H2 = round(cw * sb), round(a['height'] * sb)
    small = [area_resize(f, W2, H2) for f in fr]
    for f in small: f[f[..., 3] < 8] = 0
    small = [f.astype(np.uint8) for f in small]
    Image.fromarray(np.concatenate(small, 1), 'RGBA').save(os.path.join(out, 'base_vfx_barrier.png'), optimize=True)
    cy = int(round((ys.min() + ys.max()) / 2 * sb))
    vfx['barrier'] = {'src': 'base_vfx_barrier.png', 'fw': W2, 'fh': H2, 'ax': W2 // 2, 'ay': cy, 'frames': a['frames'], 'fps': round(1000 / a['duration'], 3), 'blend': 'add', 'loop': True, 'anchor': 'CENTER'}
    rep['assets'][aid].update({'background': 'black -> brightness alpha (additive)', 'bg_removal': kr, 'frame_isolation': iso, 'fractional_cells': frac, 'scale': round(sb, 4), 'out': f'art/{cid}/base_vfx_barrier.png'})
    # ---- 3d. portrait (linear filter UI art)
    aid = find('anime_character_portrait'); P = Image.open(os.path.join(raw, A[aid]['filename'])).convert('RGBA')
    bb = P.getbbox(); Pc = P.crop(bb)
    prof = Pc.copy(); prof.thumbnail((300, 400), Image.LANCZOS); prof.save(os.path.join(out, 'base_profile.png'), optimize=True)
    w, h = Pc.size; face = Pc.crop((int(w * .18), 0, int(w * .18) + int(w * .64), int(w * .64))).resize((144, 144), Image.LANCZOS)
    face.save(os.path.join(out, 'base_face.png'), optimize=True)
    cut = Pc.crop((0, 0, w, min(h, int(w * 1.0)))); cut.thumbnail((360, 360), Image.LANCZOS); cut.save(os.path.join(out, 'base_cutin.png'), optimize=True)
    summ = Pc.copy(); summ.thumbnail((540, 720), Image.LANCZOS); summ.save(os.path.join(out, 'summon.png'), optimize=True)
    rep['assets'][aid].update({'filter': 'linear (UI art)', 'out': ['base_profile.png', 'base_face.png', 'base_cutin.png', 'summon.png']})
    # ---- master reference (not used in battle)
    aid = find('character_sprite_master'); rgba = load(aid); k, kr = key_green_hard(rgba[..., :3]); k, _ = AP.alpha_cleanup(k, 'sprite')
    m = body_metrics(k[..., 3] > 0); s = target_h / m['h']; H0, W0 = k.shape[:2]
    Image.fromarray(harden(area_resize(k, round(W0 * s), round(H0 * s))).astype(np.uint8), 'RGBA').save(os.path.join(out, 'master_ref.png'), optimize=True)
    rep['assets'][aid].update({'use': 'reference only', 'bg_removal': kr, 'out': f'art/{cid}/master_ref.png'})

    # ---- 4. forms.json + pack.json
    form = {'base': f'art/{cid}/', 'charHeight': int(round(target_h)), 'battleHeight': int(round(target_h / 3)),
            'anims': anims, 'vfx': vfx, 'profile': 'base_profile.png', 'face': 'base_face.png', 'cutin': 'base_cutin.png',
            'battleAnims': ['idle', 'attack', 'skill', 'ult'], 'focusY': 0.3,
            'vfxUse': {k: v for k, v in (('hit', 'hit'), ('sk2', 'skill'), ('ult', 'ult')) if v in vfx}}
    json.dump([form], open(os.path.join(out, 'forms.json'), 'w'), indent=1)
    ck = SPEC['combat_kit']; pal = SPEC['visual_identity']['palette']
    pack_path = os.path.join(out, 'pack.json')
    old = json.load(open(pack_path)) if os.path.exists(pack_path) else {}
    pack = {'$schema': '../../docs/CHARACTER_ASSET_SPEC.md', 'id': cid, 'num': SPEC['character_id'], 'name': SPEC['name'],
            'rarity': {'Rare': 'R', 'Epic': 'E', 'Legend': 'L', 'Legendary': 'L', 'Mystic': 'M', 'Mythic': 'M', 'Secret': 'S', 'Zero': 'Z', 'ZERO': 'Z'}[SPEC['rarity']],
            'element': opt('element', 'ice'), 'element_source': SPEC['element'], 'role': opt('role', 'tank'), 'position': 'front', 'weapon': 'club', 'dmgType': 'phy',
            'tagline': SPEC['role'],
            'basic': {'name': ck['basic_attack']['name'], 'desc': ck['basic_attack'].get('targeting', '')},
            'skill': {'name': ck['ultimate']['name'], 'desc': ck['ultimate'].get('targeting', '')},
            # legacy stat blocks (used by UI + fallback combat); the real timeline lives in pack['combat']
            'special': {'n': ck['active_skill']['name'], 'fx': 'pillar', 'tg': 'one', 'm': 1.2, 'cd': 7},
            'passive': {'n': ck['passive']['name'], 'm': {'guard': 0.08, 'hpP': 0.08}}, 'palette': pal, 'formsFile': 'forms.json',
            'vfx': {'signature': [pal['accent_vfx']], 'style': 'crystal'},
            'points': {'hitbox': [-26, -int(target_h), 52, int(target_h)], 'hit': [0, -int(target_h * .5)], 'weapon': [30, -int(target_h * .45)], 'cast': [0, 0], 'ult': [0, -int(target_h * .5)],
                       'body': [0, -int(target_h * .5)], 'head': [4, -int(target_h * .85)], 'handR': [30, -int(target_h * .45)], 'handL': [-22, -int(target_h * .5)], 'aura': [0, -int(target_h * .5)], 'ground': [0, 0]},
            'summon': {'art': 'summon.png', 'bg': '#0d1a2a'}, 'shiny': {'hue': 300, 'sat': 1.2},
            'quotes': old.get('quotes') or ['ป้อมผลึกตั้งแล้ว!', 'ค้อนนี้ตีไม่เคยพลาด', 'หลบหลังข้าไว้!']}
    for k2 in ('combat', 'motion', 'look', 'forms', 'status', 'special', 'passive', 'basic', 'skill', 'summon', 'shiny'):
        if isinstance(old.get(k2), (dict, list)): pack[k2] = old[k2]
    if 'forms' not in pack:  # gameplay evolution tiers share the single approved art form until evolved art is delivered
        un = ck['ultimate']['name']
        pack['forms'] = [{'title': SPEC['name'], 'ult': {'n': un, 'fx': 'nova', 'tg': 'all', 'm': 1.6}},
                         {'title': SPEC['name'] + ' II', 'ult': {'n': un + ' II', 'fx': 'nova', 'tg': 'all', 'm': 1.9}},
                         {'title': SPEC['name'] + ' III', 'ult': {'n': un + ' III', 'fx': 'nova', 'tg': 'all', 'm': 2.3}}]
    json.dump(pack, open(pack_path, 'w'), indent=1, ensure_ascii=False)
    # ---- 5. QC
    qc = {}
    for role, mt in anims.items(): qc[role] = AP.qc_strip(os.path.join(out, mt['src']), mt, 'sprite', forbid_green=not PG)
    for key, mt in vfx.items(): qc['vfx.' + key] = AP.qc_strip(os.path.join(out, mt['src']), mt, 'vfx', forbid_green=not PG)
    rep['technical_qc'] = qc
    tot = {}
    for q in qc.values():
        for v in q.values(): tot[v['result']] = tot.get(v['result'], 0) + 1
    rep['technical_qc_totals'] = tot
    json.dump(rep, open(os.path.join(out, 'import_report.json'), 'w'), indent=1, default=str)
    def ok(aid, r):
        if any(str(r.get(c, 'PASS')).startswith('FAIL') for c in ('exists', 'bytes', 'sha256', 'dimensions', 'frame_isolation')): return False
        o = r.get('out'); o = o if isinstance(o, str) else ''
        for k3, q in qc.items():
            mt = anims.get(k3) or vfx.get(k3[4:]) if k3.startswith('vfx.') else anims.get(k3)
            if mt and o.endswith(mt['src']) and any(v['result'] == 'FAIL' for v in q.values()): return False
        return True
    st = {aid: ('INTEGRATED' if ok(aid, r) else 'NEEDS_REVISION') for aid, r in rep['assets'].items()}
    for aid, s_ in st.items(): AP.set_status(cid, aid, s_)
    print(json.dumps({'zip': rep['zip_integrity'], 'density': rep['density'], 'qc': tot, 'status': st}, indent=1))


if __name__ == '__main__':
    main()
