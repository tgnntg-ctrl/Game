"""Build a character's game assets from the 10-image Gemini set (docs/prompts/*_GEMINI.txt).

usage: python3 -I tools/build_gemini_char.py <src_dir> <out_dir> <char_id>
src_dir holds: model, battle_base, battle_evo, battle_max, cutin, fx_base, fx_evo, fx_max, evolve, signature
(.png or .jpg). Writes pixel-art strips + profile/face/cut-in PNGs and <out_dir>/forms.json, which is the
`forms:[...]` array for registerChar() in index.html.

Pipeline per sheet: chroma key (green) or brightness alpha (black effects) -> find rows by empty bands ->
uniform 6-column cells -> per row a shared frame box (keeps jumps/steps/motion inside the row) ->
downscale to the form's pixel size -> limited palette + hard alpha (true pixel art)."""
import sys, os, json, glob
import numpy as np
from PIL import Image

FORMS = ['base', 'evo', 'max']
TARGET_H = {'base': 64, 'evo': 66, 'max': 70}           # standing height in sprite pixels
CHAR_H = 64                                              # registry charHeight (same for all forms)
ROWS = ['idle', 'run', 'attack', 'skill2', 'skill']
FPS = {'idle': 8, 'run': 12, 'attack': 12, 'skill2': 11, 'skill': 10, 'fidget': 8, 'evolve': 8}
IMPACT = {'attack': 3, 'skill2': 3, 'skill': 4}
LOOP = {'idle', 'run'}
FX_ROWS = ['attack', 'skill', 'ult', 'spark', 'aura']
FX_GROUND = {'attack': 1, 'skill': 1, 'ult': 1, 'aura': 1, 'spark': 0}

def load(src, name):
    f = (glob.glob(f'{src}/{name}.png') + glob.glob(f'{src}/{name}.jpg') + glob.glob(f'{src}/{name}.jpeg'))[0]
    return np.array(Image.open(f).convert('RGB')).astype(float)

def key_green(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gn = g - np.maximum(r, b)
    al = np.clip((120 - gn) / 80, 0, 1)                  # greenness 40 -> opaque, 120 -> clear
    rgb = a.copy()
    spill = gn > 0
    rgb[..., 1] = np.where(spill, np.minimum(g, np.maximum(r, b) + 8), g)   # despill
    return rgb, al

def key_black(a):
    v = a.max(-1) / 255.0
    al = np.clip((v - .07) / .55, 0, 1)
    rgb = np.where(al[..., None] > 0, np.clip(a / np.maximum(al[..., None], 1e-3), 0, 255), 0)
    return rgb, al

def runs(mask, n):
    idx = np.where(mask)[0]
    if not len(idx): return None
    rs, s = [], idx[0]
    for p, q in zip(idx[:-1], idx[1:]):
        if q - p > 1: rs.append([s, p + 1]); s = q
    rs.append([s, idx[-1] + 1])
    rs = [r for r in rs if r[1] - r[0] > 6] or rs
    while len(rs) > n:
        gaps = [rs[i + 1][0] - rs[i][1] for i in range(len(rs) - 1)]
        i = int(np.argmin(gaps)); rs[i:i + 2] = [[rs[i][0], rs[i + 1][1]]]
    return rs if len(rs) == n else None

def row_bands(al, n):
    occ = (al > .5).sum(1) > 2
    r = runs(occ, n)
    if r:  # widen each band to the midpoints of the gaps so nothing is cut
        out = []
        for i, (a, b) in enumerate(r):
            top = 0 if i == 0 else (r[i - 1][1] + a) // 2
            bot = al.shape[0] if i == n - 1 else (b + r[i + 1][0]) // 2
            out.append((top, bot))
        return out
    e = np.linspace(0, al.shape[0], n + 1).astype(int)
    return [(e[i], e[i + 1]) for i in range(n)]

def col_cells(al_band, n):
    occ = (al_band > .5).sum(0) > 1
    r = runs(occ, n)
    W = al_band.shape[1]
    if r:
        cuts = [0] + [(r[i][1] + r[i + 1][0]) // 2 for i in range(n - 1)] + [W]
        return [(cuts[i], cuts[i + 1]) for i in range(n)]
    e = np.linspace(0, W, n + 1).astype(int)
    return [(e[i], e[i + 1]) for i in range(n)]

def keep_main(al, min_frac=.02):
    """drop specks/neighbour fragments: keep connected blobs >= min_frac of the largest."""
    from collections import deque
    m = al > .35; H, W = m.shape; lab = np.zeros((H, W), int); sizes = [0]; cur = 0
    for y in range(H):
        for x in range(W):
            if m[y, x] and not lab[y, x]:
                cur += 1; q = deque([(y, x)]); lab[y, x] = cur; n = 0
                while q:
                    cy, cx = q.popleft(); n += 1
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = cy + dy, cx + dx
                            if 0 <= ny < H and 0 <= nx < W and m[ny, nx] and not lab[ny, nx]:
                                lab[ny, nx] = cur; q.append((ny, nx))
                sizes.append(n)
    if cur == 0: return al
    big = max(sizes); ok = np.array([s >= big * min_frac for s in sizes]); ok[0] = False
    grow = ok[lab]
    # keep soft edge pixels next to kept blobs
    from numpy.lib.stride_tricks import sliding_window_view as sw
    pad = np.pad(grow, 1); near = sw(pad, (3, 3)).any((-1, -2))
    return al * near

def downscale(rgb, al, s):
    """premultiplied box downscale by factor s (<1)."""
    H, W = al.shape; nw, nh = max(1, round(W * s)), max(1, round(H * s))
    pm = np.dstack([rgb * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(pm, 'RGBA').resize((nw, nh), Image.BOX)
    p = np.array(im).astype(float); a = p[..., 3] / 255
    c = np.where(a[..., None] > 0, p[..., :3] / np.maximum(a[..., None], 1e-3), 0)
    return c.clip(0, 255), a

def pixelize(rgb, al, colors=40, hard=True):
    a = (al > .5).astype(float) if hard else al
    img = Image.fromarray(rgb.astype(np.uint8), 'RGB')
    q = np.array(img.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')).astype(float)
    return q, a

def to_img(rgb, al):
    return Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8), 'RGBA')

def sheet_rows(rgb, al, nrows, ncols, char=True):
    """returns list of rows; each row = list of (frame_rgb, frame_al) in a shared box + anchor info."""
    rows = []
    for (y0, y1) in row_bands(al, nrows):
        cells = col_cells(al[y0:y1], ncols)
        frames = []
        for (x0, x1) in cells:
            fa = al[y0:y1, x0:x1]
            fa = keep_main(fa, .03 if char else .004)
            frames.append((rgb[y0:y1, x0:x1], fa, x0, x1))
        rows.append((y0, y1, frames))
    return rows

def row_strip(frames, s, char=True, ground=True, colors=40):
    """frames: list of (rgb, al, x0, x1) cells of one row. Scales by s, crops all to one shared box so the
    motion inside the cells is kept, returns strip image + frame size + anchor."""
    sc = [downscale(r, a, s) for r, a, _, _ in frames]
    if char: sc = [pixelize(r, a, colors) for r, a in sc]
    H = max(a.shape[0] for _, a in sc); W = max(a.shape[1] for _, a in sc)
    canv = []
    for r, a in sc:   # pad every cell to the same size (cells are nearly equal)
        R = np.zeros((H, W, 3)); A = np.zeros((H, W)); dx = 0
        if not char:      # effects: centre each frame's content horizontally (cell borders are only guesses)
            xs = np.where((a > .05).any(0))[0]
            if len(xs): dx = int(W // 2 - (xs.min() + xs.max()) // 2)
        h, w = a.shape; x0 = max(0, dx); sx = max(0, -dx); ww = min(w - sx, W - x0)
        R[:h, x0:x0 + ww] = r[:, sx:sx + ww]; A[:h, x0:x0 + ww] = a[:, sx:sx + ww]; canv.append((R, A))
    occ = np.zeros((H, W), bool)
    for _, a in canv: occ |= a > .05
    ys, xs = np.where(occ)
    if not len(ys): return None
    by0, by1, bx0, bx1 = max(0, ys.min() - 2), min(H, ys.max() + 3), max(0, xs.min() - 2), min(W, xs.max() + 3)
    fw, fh = bx1 - bx0, by1 - by0
    strip = Image.new('RGBA', (fw * len(canv), fh))
    feet = []
    for k, (r, a) in enumerate(canv):
        strip.paste(to_img(r[by0:by1, bx0:bx1], a[by0:by1, bx0:bx1]), (k * fw, 0))
        yy = np.where((a > .5).any(1))[0]
        if len(yy): feet.append(yy.max())
    if char:
        ay = int(np.median(feet)) - by0 + 1 if feet else fh     # the row's ground line
        ax = W // 2 - bx0                                        # cell centre
    else:
        ax = W // 2 - bx0
        ay = (max(feet) - by0) if (ground and feet) else fh // 2
    return strip, int(fw), int(fh), int(ax), int(ay)

def idle_height(al_row_frames):
    hs = []
    for _, a, _, _ in al_row_frames:
        yy = np.where((a > .5).any(1))[0]
        if len(yy): hs.append(yy.max() - yy.min())
    return float(np.median(hs))

def fig_crop(rgb, al, box):
    x0, x1 = box
    a = keep_main(al[:, x0:x1], .03); ys, xs = np.where(a > .5)
    y0, y1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return rgb[y0:y1, x0 + cx0:x0 + cx1], a[y0:y1, cx0:cx1]

def main(src, out, cid):
    os.makedirs(out, exist_ok=True)
    forms = []
    scale = {}
    # ---------- battle sheets ----------
    for fm in FORMS:
        rgb, al = key_green(load(src, f'battle_{fm}'))
        rows = sheet_rows(rgb, al, 5, 6)
        s = TARGET_H[fm] / idle_height(rows[0][2]); scale[fm] = s
        F = {'base': f'art/{cid}/', 'charHeight': CHAR_H, 'battleHeight': 32, 'anims': {}, 'vfx': {}, 'focusY': .3,
             'vfxUse': {'hit': 'attack', 'sk2': 'skill', 'ult': 'ult'},
             'battleAnims': ['idle', 'fidget', 'attack', 'skill', 'skill2', 'run']}
        for name, (_, _, frames) in zip(ROWS, rows):
            st, fw, fh, ax, ay = row_strip(frames, s)
            fn = f'{fm}_{name}.png'; st.save(f'{out}/{fn}')
            A = {'src': fn, 'fw': fw, 'fh': fh, 'ax': ax, 'ay': ay, 'frames': 6, 'fps': FPS[name], 'loop': name in LOOP}
            if name in IMPACT: A['impact'] = IMPACT[name]
            F['anims'][name] = A
            print(fm, name, fw, fh)
        forms.append(F)
    # ---------- signature (fidget) ----------
    rgb, al = key_green(load(src, 'signature'))
    for F, fm, (_, _, frames) in zip(forms, FORMS, sheet_rows(rgb, al, 3, 6)):
        s = TARGET_H[fm] / idle_height(frames[:1])
        st, fw, fh, ax, ay = row_strip(frames, s)
        st.save(f'{out}/{fm}_fidget.png')
        F['anims']['fidget'] = {'src': f'{fm}_fidget.png', 'fw': fw, 'fh': fh, 'ax': ax, 'ay': ay, 'frames': 6, 'fps': FPS['fidget'], 'loop': False}
    # ---------- evolution (stored on the form it evolves FROM) ----------
    rgb, al = key_green(load(src, 'evolve'))
    for F, fm, (_, _, frames) in zip(forms[:2], FORMS[:2], sheet_rows(rgb, al, 2, 6)):
        s = TARGET_H[fm] / idle_height(frames[:1])
        st, fw, fh, ax, ay = row_strip(frames, s)
        st.save(f'{out}/{fm}_evolve.png')
        F['anims']['evolve'] = {'src': f'{fm}_evolve.png', 'fw': fw, 'fh': fh, 'ax': ax, 'ay': ay, 'frames': 6, 'fps': FPS['evolve'], 'loop': False}
    # ---------- effects ----------
    for F, fm in zip(forms, FORMS):
        rgb, al = key_black(load(src, f'fx_{fm}'))
        for name, (_, _, frames) in zip(FX_ROWS, sheet_rows(rgb, al, 5, 6, char=False)):
            r = row_strip(frames, scale[fm], char=False, ground=FX_GROUND[name])
            if not r: continue
            st, fw, fh, ax, ay = r
            fn = f'{fm}_vfx_{name}.png'; st.save(f'{out}/{fn}')
            F['vfx'][name] = {'src': fn, 'fw': fw, 'fh': fh, 'ax': ax, 'ay': ay, 'frames': 6}
    # ---------- model sheet -> profile + face ----------
    rgb, al = key_green(load(src, 'model'))
    band = row_bands(al, 1)[0]
    cells = col_cells(al[band[0]:band[1]], 3)
    for F, fm, box in zip(forms, FORMS, cells):
        r, a = fig_crop(rgb[band[0]:band[1]], al[band[0]:band[1]], box)
        s = 150 / a.shape[0]
        pr, pa = pixelize(*downscale(r, a, s), colors=48)
        to_img(pr, pa).save(f'{out}/{fm}_profile.png'); F['profile'] = f'{fm}_profile.png'
        # face: skin-coloured pixels in the upper half -> square crop around the head
        H = a.shape[0]; up = r[:H // 2]; ua = a[:H // 2] > .5
        R, G, B = up[..., 0], up[..., 1], up[..., 2]
        skin = ua & (R > 170) & (G > 120) & (B > 80) & (R > G) & (G > B) & (R - B > 40) & (R - B < 140)
        ys, xs = np.where(skin)
        cy, cx = (int(np.median(ys)), int(np.median(xs))) if len(ys) else (H // 4, a.shape[1] // 2)
        half = int(H * .2)
        y0, x0 = max(0, cy - half - int(H * .03)), max(0, cx - half)
        fr, fa = r[y0:y0 + 2 * half, x0:x0 + 2 * half], a[y0:y0 + 2 * half, x0:x0 + 2 * half]
        fs = 96 / max(fr.shape[:2])
        qr, qa = pixelize(*downscale(fr, fa, fs), colors=40)
        to_img(qr, qa).save(f'{out}/{fm}_face.png'); F['face'] = f'{fm}_face.png'
    # ---------- cut-in sheet -> 3 panels ----------
    rgb, al = key_green(load(src, 'cutin'))
    band = row_bands(al, 1)[0]
    for F, fm, box in zip(forms, FORMS, col_cells(al[band[0]:band[1]], 3)):
        r, a = fig_crop(rgb[band[0]:band[1]], al[band[0]:band[1]], box)
        s = min(1, 360 / a.shape[0])
        cr, ca = pixelize(*downscale(r, a, s), colors=64)
        to_img(cr, ca).save(f'{out}/{fm}_cutin.png'); F['cutin'] = f'{fm}_cutin.png'
    json.dump(forms, open(f'{out}/forms.json', 'w'))
    print('ok', len(os.listdir(out)), 'files')

if __name__ == '__main__':
    main(*sys.argv[1:4])
