"""Build KAITO (BASE / EVO / MAX) game assets from the green-screen delivery.

usage: python3 -I tools/build_kaito.py <asset_dir> <out_dir>
  <asset_dir> holds 01_master_green ... 08_icons (both zip parts unpacked together)

Frames are located per row from the art itself (dark outline / foreground
projection), never from a fixed grid; every value below that is not detected
was checked visually against the sheets and is listed explicitly.
"""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- keying
def key(rgb):
    """green screen -> RGBA. Keeps cyan/white VFX (g~b) and despills edges."""
    a = rgb.astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gn = g - np.maximum(r, b)                       # greenness
    al = np.clip((150 - gn) / 110, 0, 1)            # gn<=40 opaque, >=150 clear
    g2 = np.where(gn > 0, np.maximum(r, b), g)
    out = np.dstack([r, g2, b, al * 255])
    out[al < .08] = 0
    return out.clip(0, 255).astype(np.uint8)

def fgmask(rgb):
    r, g, b = [rgb[..., i].astype(int) for i in range(3)]
    return (g - np.maximum(r, b)) < 60

def darkmask(rgb):
    return rgb.max(axis=2) < 80

def runs(v, thr, mingap):
    on = v > thr; out = []; i = 0; n = len(v)
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]: j += 1
            out.append([i, j]); i = j
        else: i += 1
    m = []
    for s, e in out:
        if m and s - m[-1][1] < mingap: m[-1][1] = e
        else: m.append([s, e])
    return m

def bands(rgb, nrows=None):
    fg = fgmask(rgb); H = fg.shape[0]; p = fg.sum(1)
    if nrows:
        hb = H / nrows; cuts = [0]
        for k in range(1, nrows):
            c = int(k * hb); lo, hi = int(c - hb * .25), int(c + hb * .25)
            cuts.append(lo + int(np.argmin(p[lo:hi])))
        cuts.append(H)
        return [(cuts[i], cuts[i + 1]) for i in range(nrows)]
    r = [(a, b) for a, b in runs(p, 2, 12) if b - a > 15]
    # extend each band to the midpoint of the gap to its neighbours
    ext = []
    for i, (a, b) in enumerate(r):
        top = 0 if i == 0 else (r[i - 1][1] + a) // 2
        bot = H if i == len(r) - 1 else (b + r[i + 1][0]) // 2
        ext.append((top, bot))
    return ext

def dark_centers(rgb, y0, y1):
    d = darkmask(rgb[y0:y1]); p = np.convolve(d.sum(0).astype(float), np.ones(9) / 9, 'same')
    cl = [c for c in runs(p, 2.0, 40) if d[:, c[0]:c[1]].sum() > 250]
    return [(c[0] + c[1]) // 2 for c in cl]

def fg_centers(rgb, y0, y1):
    fg = fgmask(rgb[y0:y1])
    cl = [c for c in runs(fg.sum(0), 1, 14) if fg[:, c[0]:c[1]].sum() > 400]
    return [(c[0] + c[1]) // 2 for c in cl]

def even_centers(W, n):
    return [int((i + .5) * W / n) for i in range(n)]

def cells(centers, W):
    c = centers; out = []
    for i in range(len(c)):
        L = (c[i - 1] + c[i]) // 2 if i else max(0, c[0] - (c[1] - c[0]) // 2)
        R = (c[i] + c[i + 1]) // 2 if i < len(c) - 1 else min(W, c[-1] + (c[-1] - c[-2]) // 2)
        out.append((L, R))
    return out

def clean(rgba):
    """drop fragments of neighbouring frames that leak in at the cell sides"""
    al = rgba[..., 3] > 76
    lab, n = ndimage.label(al, structure=np.ones((3, 3)))
    if n <= 1: return rgba
    sizes = ndimage.sum(al, lab, range(1, n + 1)); big = sizes.max()
    W = al.shape[1]; drop = np.zeros(n + 1, bool)
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        touches = sl[1].start <= 1 or sl[1].stop >= W - 1
        if touches and sizes[i - 1] < .2 * big: drop[i] = True
    soft = ndimage.binary_dilation(drop[lab], iterations=2)
    out = rgba.copy(); out[soft & ~(lab > 0) | drop[lab]] = 0
    return out

def save(im, fn):
    """256-colour palette PNG with alpha (keeps the art, ~3x smaller)"""
    im.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(os.path.join(OUT, fn), optimize=True)

def own_slices(band, cs):
    """cut a keyed row into frames by ownership instead of hard cell walls:
    each connected shape belongs to the frame whose cell holds its centroid and
    is kept whole (up to the neighbouring cells), so VFX that reach past the
    midpoint are not cut, and pieces of the neighbour frames are left out.
    A shape wider than ~1.6 cells (two frames fused together) is split at the walls."""
    al = band[..., 3] > 30
    lab, n = ndimage.label(al, structure=np.ones((3, 3)))
    owner = np.full(n + 1, -1)
    W = band.shape[1]
    bounds = np.array([L for L, R in cs] + [cs[-1][1]])
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        xs = np.where((lab[sl] == k).any(0))[0] + sl[1].start
        cx = (xs.min() + xs.max()) / 2; i = int(np.clip(np.searchsorted(bounds, cx, 'right') - 1, 0, len(cs) - 1))
        if xs.max() - xs.min() <= 1.6 * (cs[i][1] - cs[i][0]): owner[k] = i
    own = owner[lab]                       # -1 = shared / background
    out = []
    for i, (L, R) in enumerate(cs):
        WL = cs[i - 1][0] if i else 0; WR = cs[i + 1][1] if i < len(cs) - 1 else W
        sub = band[:, WL:WR].copy(); o = own[:, WL:WR]; x = np.arange(WL, WR)[None, :]
        incell = (x >= L) & (x < R)
        keep = (o == i) | ((o == -1) & incell)
        sub[~keep] = 0
        out.append((sub, WL))
    return out

# ---------------------------------------------------------------- sheets
def load(rel):
    return np.array(Image.open(os.path.join(SRC, rel)).convert('RGB'))

def slice_row(rgb, y0, y1, centers, fit=True):
    """returns list of (rgba, ax, ay) with a shared ground line"""
    W = rgb.shape[1]; cs = cells(centers, W); n = len(centers)
    xs = np.array(centers, float)
    if fit and n >= 3:
        k = np.polyfit(np.arange(n), xs, 1); fx = np.polyval(k, np.arange(n))
        if np.abs(fx - xs).max() < 30: xs = fx
    foot = []
    for L, R in cs:
        d = darkmask(rgb[y0:y1, L:R]); rows = np.where(d.sum(1) >= 3)[0]
        foot.append(rows.max() if len(rows) else None)
    fv = [f for f in foot if f is not None]; gy = int(np.median(fv)) if fv else (y1 - y0) - 4
    out = []
    for i, (sub, WL) in enumerate(own_slices(key(rgb[y0:y1]), cs)):
        out.append((sub, float(xs[i] - WL), float(gy)))
    return out

def char_height(fr):
    rgba = fr[0]; ys = np.where((rgba[..., 3] > 128).any(1))[0]
    return ys.max() - ys.min() + 1

def scale_frames(frames, s):
    if abs(s - 1) < .02: return frames
    out = []
    for rgba, ax, ay in frames:
        im = Image.fromarray(rgba, 'RGBA').convert('RGBa')
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS).convert('RGBA')
        out.append((np.array(im), ax * s, ay * s))
    return out

def pack(frames, name):
    """trim + place every frame on one shared cell with a common foot anchor"""
    trimmed = []
    for rgba, ax, ay in frames:
        ys, xs = np.where(rgba[..., 3] > 0)
        if len(xs) == 0: trimmed.append((rgba[:1, :1], 0, 0)); continue
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        trimmed.append((rgba[y0:y1, x0:x1], ax - x0, ay - y0))
    L = int(np.ceil(max(t[1] for t in trimmed))) + 1
    R = int(np.ceil(max(t[0].shape[1] - t[1] for t in trimmed))) + 1
    T = int(np.ceil(max(t[2] for t in trimmed))) + 1
    Bm = int(np.ceil(max(t[0].shape[0] - t[2] for t in trimmed))) + 1
    cw, ch = L + R, T + Bm
    strip = Image.new('RGBA', (cw * len(trimmed), ch), (0, 0, 0, 0))
    for i, (im, ax, ay) in enumerate(trimmed):
        strip.alpha_composite(Image.fromarray(im, 'RGBA'), (int(round(i * cw + L - ax)), int(round(T - ay))))
    fn = f'{name}.png'; save(strip, fn)
    return {'src': fn, 'fw': cw, 'fh': ch, 'ax': L, 'ay': T, 'frames': len(trimmed)}

# ---------------------------------------------------------------- plan
FORMS = {
    'base': dict(raw='02_raw/asset_14.png', skill='03_skill/asset_04.png', combat='07_combat/BASE_01.png',
                 cutin='05_cutin_green/BASE_15.png', vfx='06_vfx/BASE_22.png', evo='04_evolution/asset_24.png', row=0),
    'evo':  dict(raw='02_raw/asset_28.png', skill='03_skill/asset_23.png', combat='07_combat/EVO_06.png',
                 cutin='05_cutin_green/EVO_11.png', vfx='06_vfx/EVO_21.png', evo='04_evolution/asset_25.png', row=1),
    'max':  dict(raw='02_raw/asset_27.png', skill='03_skill/asset_26.png', combat='07_combat/MAX_20.png',
                 cutin='05_cutin_green/MAX_12.png', vfx='06_vfx/MAX_29.png', evo=None, row=2),
}
# rows of 02_raw: idle, fidget, basic attack, skill (auto skill), showcase.
# Frame counts verified visually; where the dark-outline detector merges or misses
# frames hidden inside large VFX, centers come from the foreground projection
# ('fg') or are listed by hand (measured on the sheet).
RAW_FIX = {
    ('base', 3): 'fg',                                                   # 10 frames
    ('evo', 3): 'fg',                                                    # 7 frames
    ('max', 3): [107, 261, 437, 594, 767, 975, 1225, 1488, 1686],        # 9 frames
    ('max', 4): 'fg',
}
SKILL_FIX = {'max': [91, 249, 416, 589, 757, 936, 1136, 1324, 1555, 1840, 2090]}  # 11 frames
EVO_FIX = {'base': [91, 254, 420, 603, 759, 945, 1117, 1273, 1465, 1668, 1862, 2059],  # 12 frames
           'evo': [93, 264, 434, 597, 776, 977, 1187, 1381, 1598, 1823, 2048]}         # 11 frames
EXPECT_RAW = {'base': [8, 6, 8, 10, 5], 'evo': [8, 6, 8, 7, 3], 'max': [8, 8, 9, 9, 3]}
EXPECT_SKILL = {'base': 10, 'evo': 12, 'max': 11}
COMBAT_ROWS = ['walk', 'run', 'dash', 'dodge', 'guard', 'hit', 'victory', 'defeat']
EXPECT_COMBAT = {'base': [8] * 8, 'evo': [8] * 8, 'max': [10, 10, 10, 12, 10, 10, 10, 10]}
# impact frame (first frame where the blade/VFX connects) per action, checked on contact sheets
IMPACT = {'base': {'attack': 4, 'skill2': 6, 'skill': 6},
          'evo':  {'attack': 4, 'skill2': 4, 'skill': 8},
          'max':  {'attack': 5, 'skill2': 5, 'skill': 7}}
FPS = {'idle': 8, 'fidget': 8, 'attack': 14, 'skill2': 12, 'skill': 10, 'walk': 10, 'run': 14, 'dash': 14,
       'dodge': 14, 'guard': 10, 'hit': 12, 'victory': 8, 'defeat': 10, 'evolve': 9}
LOOP = {'idle', 'walk', 'run'}
# 06_vfx rows differ per form (checked visually)
VFX_ROWS = {'base': ['aura', 'slash', 'burst'], 'evo': ['cross', 'tornado', 'burst'], 'max': ['aura', 'slash', 'burst']}
VFX_ANCHOR = {'base': ['bottom', 'center', 'bottom'], 'evo': ['center', 'bottom', 'bottom'], 'max': ['bottom', 'bottom', 'bottom']}
# 07_combat costume matches the form's own idle sheet only for MAX; BASE/EVO combat
# sheets show a white-coat outfit, so the game does not mix them into battle.
COMBAT_MATCHES = {'base': False, 'evo': False, 'max': True}

def row_centers(rgb, y0, y1, fix):
    if fix == 'fg': return fg_centers(rgb, y0, y1)
    if isinstance(fix, list): return fix
    return dark_centers(rgb, y0, y1)

manifest = {'character': 'kaito', 'rarity': 'R', 'position': 'front', 'role': 'fighter',
            'element': 'wind/lightning', 'master_variant': '01_master_green/combined_variant_1.png', 'forms': {}}
problems = []

def check(label, got, want):
    if got != want: problems.append(f'{label}: {got} frames, expected {want}')

master = load('01_master_green/combined_variant_1.png')
mb = bands(master)[0]
m_cent = fg_centers(master, *mb)[:3]           # three full-body showcases, BASE/EVO/MAX

prof = load('08_icons/profile_00.png'); pbands = bands(prof)
icons = load('08_icons/skill_05.png'); ibands = bands(icons)

for form, F in FORMS.items():
    M = {'anims': {}}
    raw = load(F['raw']); rb = bands(raw)
    check(f'{form} raw rows', len(rb), 5)
    names = ['idle', 'fidget', 'attack', 'skill2', 'showcase']
    rows = {}
    for ri, (y0, y1) in enumerate(rb[:5]):
        cs = row_centers(raw, y0, y1, RAW_FIX.get((form, ri)))
        check(f'{form} raw row {ri} ({names[ri]})', len(cs), EXPECT_RAW[form][ri])
        rows[names[ri]] = slice_row(raw, y0, y1, cs, fit=ri != 4)
    H0 = char_height(rows['idle'][0])                       # reference character height
    M['charHeight'] = int(H0)
    for nm in ['idle', 'fidget', 'attack', 'skill2']:
        M['anims'][nm] = pack(rows[nm], f'{form}_{nm}')

    sk = load(F['skill']); (y0, y1), = [(0, sk.shape[0])]
    cs = SKILL_FIX.get(form) or dark_centers(sk, 0, sk.shape[0])
    check(f'{form} special', len(cs), EXPECT_SKILL[form])
    fr = slice_row(sk, 0, sk.shape[0], cs, fit=False)
    fr = scale_frames(fr, H0 / char_height(fr[0]))
    M['anims']['skill'] = pack(fr, f'{form}_skill')

    cb = load(F['combat']); cbands = bands(cb, 8)
    s_cb = None
    for ri, (y0, y1) in enumerate(cbands):
        cs = dark_centers(cb, y0, y1)
        check(f'{form} combat {COMBAT_ROWS[ri]}', len(cs), EXPECT_COMBAT[form][ri])
        fr = slice_row(cb, y0, y1, cs)
        if s_cb is None: s_cb = H0 / char_height(fr[0])
        M['anims'][COMBAT_ROWS[ri]] = pack(scale_frames(fr, s_cb), f'{form}_{COMBAT_ROWS[ri]}')

    if F['evo']:
        ev = load(F['evo']); cs = EVO_FIX[form]
        fr = slice_row(ev, 0, ev.shape[0], cs, fit=False)
        fr = scale_frames(fr, H0 / char_height(fr[0]))
        M['anims']['evolve'] = pack(fr, f'{form}_evolve')

    for nm, a in M['anims'].items():
        a['fps'] = FPS[nm]; a['loop'] = nm in LOOP
        if nm in IMPACT[form]: a['impact'] = IMPACT[form][nm]

    # showcase / profile: full body from the master sheet (variant 1)
    i = F['row']; L, R = cells(m_cent, master.shape[1])[i]
    if i == 2: R = min(R, 1300)                              # keep the MAX body, not the head grid
    sc = clean(key(master[mb[0]:mb[1], L:R])); ys, xs = np.where(sc[..., 3] > 0)
    save(Image.fromarray(sc[ys.min():ys.max() + 1, xs.min():xs.max() + 1]), f'{form}_profile.png')
    M['profile'] = f'{form}_profile.png'

    # portrait expressions (8) and skill icons (6) for this form
    y0, y1 = pbands[i]; ex = []
    for L, R in cells(even_centers(prof.shape[1], 8), prof.shape[1]):
        c = key(prof[y0:y1, L:R]); ys, xs = np.where(c[..., 3] > 0)
        ex.append(Image.fromarray(c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]))
    S = 144; pst = Image.new('RGBA', (S * 8, S))
    for k, im in enumerate(ex):
        im.thumbnail((S, S), Image.LANCZOS); pst.alpha_composite(im, (k * S + (S - im.width) // 2, S - im.height))
    save(pst, f'{form}_faces.png')
    # single neutral face for small portrait slots (team slots, battle cards, chips)
    fc = Image.fromarray(key(prof[y0:y1, cells(even_centers(prof.shape[1], 8), prof.shape[1])[0][0]:cells(even_centers(prof.shape[1], 8), prof.shape[1])[0][1]]))
    bb = fc.getbbox(); fc = fc.crop(bb); fc.thumbnail((256, 256), Image.LANCZOS)
    sq = Image.new('RGBA', (max(fc.size), max(fc.size))); sq.alpha_composite(fc, ((sq.width - fc.width) // 2, sq.height - fc.height))
    save(sq, f'{form}_face.png'); M['face'] = f'{form}_face.png'
    M['faces'] = {'src': f'{form}_faces.png', 'size': S, 'n': 8}
    y0, y1 = ibands[i]; cs = fg_centers(icons, y0, y1); check(f'{form} skill icons', len(cs), 6)
    S = 96; ist = Image.new('RGBA', (S * 6, S))
    for k, (L, R) in enumerate(cells(cs, icons.shape[1])):
        c = clean(key(icons[y0:y1, L:R])); ys, xs = np.where(c[..., 3] > 0)
        im = Image.fromarray(c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]); im.thumbnail((S, S), Image.LANCZOS)
        ist.alpha_composite(im, (k * S + (S - im.width) // 2, (S - im.height) // 2))
    save(ist, f'{form}_icons.png')
    M['icons'] = {'src': f'{form}_icons.png', 'size': S, 'n': 6}

    # cut-in overlay
    ci = key(load(F['cutin'])); ys, xs = np.where(ci[..., 3] > 0)
    im = Image.fromarray(ci[ys.min():ys.max() + 1, xs.min():xs.max() + 1]); im.thumbnail((960, 960), Image.LANCZOS)
    save(im, f'{form}_cutin.png')
    M['cutin'] = f'{form}_cutin.png'

    # separate VFX: aura (ground), slash arc, impact burst — 8 frames each on an even grid
    vx = load(F['vfx']); vb = bands(vx); check(f'{form} vfx rows', len(vb), 3)
    M['vfx'] = {}
    for vn, (y0, y1), anc in zip(VFX_ROWS[form], vb, VFX_ANCHOR[form]):
        cs = even_centers(vx.shape[1], 8); fr = []
        cl = cells(cs, vx.shape[1])
        for (L, R) in cl:      # VFX art is not centred in its grid cell: plain cells + fragment cleanup
            c = clean(key(vx[y0:y1, L:R]))
            fr.append((c, (R - L) / 2, (y1 - y0) / 2 if anc == 'center' else float(y1 - y0)))
        p = pack(fr, f'{form}_vfx_{vn}'); p['fps'] = 16; p['anchor'] = anc
        M['vfx'][vn] = p
    M['combat_costume_matches'] = COMBAT_MATCHES[form]
    if not COMBAT_MATCHES[form]: problems.append(f'{form} 07_combat: costume differs from 02_raw (white coat) - kept for viewer only')
    manifest['forms'][form] = M

manifest['problems'] = problems
json.dump(manifest, open(os.path.join(OUT, 'manifest.json'), 'w'), indent=1)
print('\n'.join(problems) or 'all frame counts match')
tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print('files', len(os.listdir(OUT)), 'bytes', tot)
