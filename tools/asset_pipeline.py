#!/usr/bin/env python3
"""KAITO Asset Pipeline (spec: docs/spec/06_ASSET_PROCESSING_RENDERING.md, guide: docs/ASSET_PIPELINE.md)

RAW -> inspect -> background removal -> frame segmentation -> alpha cleanup -> edge cleanup
    -> pivot alignment -> scale normalization -> (atlas) -> technical QC -> visual QC evidence

usage (from repo root, always with python3 -I):
  python3 -I tools/asset_pipeline.py process <import.json> [--only ID]   process RAW assets listed in an import manifest
  python3 -I tools/asset_pipeline.py qc <char_id> [--out DIR]             technical QC of an installed character (art/<id>)
  python3 -I tools/asset_pipeline.py atlas <char_id> [--out DIR]          build trimmed texture atlas (+metadata) for a character
  python3 -I tools/asset_pipeline.py visual <char_id> --out DIR           visual QC sheets (white/black/grey/day/night/busy) + GIF previews

Rules enforced here:
  * RAW files are read only. Outputs never overwrite an existing file inside a PROTECTED master folder.
  * Background is removed only where it is connected to the image border (flood fill through key-coloured pixels).
    Key-coloured regions enclosed by the character are reported, never silently guessed.
  * Black background is accepted for VFX only (alpha from brightness, blend = additive).
  * A component that crosses a frame boundary, or a frame-count mismatch, REJECTS the asset with its ID.
  * Trimming always records the trim rect and offset so the renderer restores the original position.
"""
import sys, os, json, hashlib, math
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROTECTED = ['art/kaito', 'art/rook']           # approved Character Masters: never overwrite
REF_HEIGHT = 125                                 # Kaito base standing height in sprite px (approved master)
SCALE_CLASS = {'human': 1.0, 'small': 0.8, 'large': 1.25, 'robot': 1.3, 'boss': 1.7, 'pet': 0.45}
KEYS = {'green': (0, 255, 0), 'magenta': (255, 0, 255)}
STATUSES = ['RAW', 'PROCESSING', 'TECHNICAL_QC', 'VISUAL_QC', 'NEEDS_REVISION', 'REJECTED', 'APPROVED', 'INTEGRATED']


class Reject(Exception):
    def __init__(self, aid, why, status='REJECTED'):
        super().__init__(f'{aid}: {why}'); self.aid, self.why, self.status = aid, why, status


def rel(p): return os.path.relpath(os.path.abspath(p), ROOT)


def is_protected(path):
    r = rel(path).replace('\\', '/')
    return any(r == d or r.startswith(d + '/') for d in PROTECTED)


def safe_write(path, writer, allow_new_in_protected=True):
    """Never overwrite a file inside a protected master folder; new files there are allowed (e.g. atlas)."""
    if is_protected(path) and os.path.exists(path):
        raise Reject(rel(path), 'refusing to overwrite a file in an approved Character Master folder', 'REJECTED')
    os.makedirs(os.path.dirname(os.path.abspath(path)) or '.', exist_ok=True)
    writer(path)


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f: h.update(f.read())
    return h.hexdigest()[:16]


# ------------------------------------------------------------------ inspect
def inspect(path):
    try:
        with Image.open(path) as im: im.verify()
    except Exception as e:
        raise Reject(rel(path), f'file integrity: {e}')
    im = Image.open(path)
    info = {'file': rel(path), 'size': list(im.size), 'mode': im.mode, 'sha': sha(path)}
    rgba = np.array(im.convert('RGBA')).astype(np.int32)
    return info, rgba


def border(a, w=2):
    return np.concatenate([a[:w].reshape(-1, a.shape[-1]), a[-w:].reshape(-1, a.shape[-1]),
                           a[:, :w].reshape(-1, a.shape[-1]), a[:, -w:].reshape(-1, a.shape[-1])])


def detect_bg(rgba):
    """-> 'transparent' | 'green' | 'magenta' | 'black' | 'unknown' plus evidence."""
    b = border(rgba)
    if (b[:, 3] < 8).mean() > .9: return 'transparent', {'border_transparent': float((b[:, 3] < 8).mean())}
    r, g, bl = b[:, 0], b[:, 1], b[:, 2]
    fr = {'green': float(((g > 180) & (r < 90) & (bl < 90)).mean()),
          'magenta': float(((r > 180) & (bl > 180) & (g < 90)).mean()),
          'black': float((np.maximum(np.maximum(r, g), bl) < 24).mean())}
    k = max(fr, key=fr.get)
    return (k if fr[k] > .85 else 'unknown'), fr


# ------------------------------------------------------------------ background removal
def key_dist(rgb, key):
    return np.sqrt(((rgb - np.array(key)) ** 2).sum(-1))


def remove_key(rgba, key_name, tol=110, strict=40, palette_green=False):
    """palette_green: the character spec palette contains green -> never treat enclosed green as background."""
    """Flood fill from the border through key-like pixels only. Returns rgba, report."""
    key = KEYS[key_name]; rgb = rgba[..., :3].astype(np.float32)
    d = key_dist(rgb, key)
    cand = d < tol
    lab, n = ndimage.label(cand)
    edge_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge_labels))
    # enclosed key-like regions: pure key (d<strict) holes are background gaps (e.g. between legs) -> removed + reported;
    # key-like but not pure (costume colour close to the key) -> kept + reported as ambiguous
    rep = {'enclosed_pure': 0, 'enclosed_pure_px': 0, 'ambiguous': 0, 'ambiguous_px': 0}
    for L in range(1, n + 1):
        if L in edge_labels: continue
        m = lab == L
        gnm = (rgb[..., 1] - np.maximum(rgb[..., 0], rgb[..., 2]))[m]
        if (d[m] < strict).mean() > .9 or (not palette_green and np.median(gnm) > 80 and (gnm > 40).mean() > .9):
            bg |= m; rep['enclosed_pure'] += 1; rep['enclosed_pure_px'] += int(m.sum())
        else:
            rep['ambiguous'] += 1; rep['ambiguous_px'] += int(m.sum())
    out = rgba.copy(); out[bg] = 0
    # edge decontamination: only pixels touching removed background (1 px ring), never the interior
    ring = ndimage.binary_dilation(bg) & ~bg
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    if key_name == 'green':
        spill = g - np.maximum(r, b)
        fix = ring & (spill > 0)
        out[..., 1] = np.where(fix, np.maximum(r, b), out[..., 1])
        mostly = ring & (spill > 90)                       # anti-aliased blend that is mainly key colour
    else:
        spill = np.minimum(r, b) - g
        fix = ring & (spill > 0)
        out[..., 0] = np.where(fix, np.maximum(g, r - spill), out[..., 0])
        out[..., 2] = np.where(fix, np.maximum(g, b - spill), out[..., 2])
        mostly = ring & (spill > 90)
    out[mostly] = 0
    rep.update({'bg_px': int(bg.sum()), 'despilled_px': int(fix.sum()), 'edge_dropped_px': int(mostly.sum())})
    return out, rep


def remove_black(rgba, lo=.06, span=.5):
    """VFX only: brightness -> alpha, un-premultiply colour (additive-ready straight alpha)."""
    rgb = rgba[..., :3].astype(np.float32)
    v = rgb.max(-1) / 255.0
    al = np.clip((v - lo) / span, 0, 1)
    col = np.where(al[..., None] > 0, np.clip(rgb / np.maximum(al[..., None], 1e-3), 0, 255), 0)
    out = np.dstack([col, al * 255]).astype(np.int32)
    return out, {'mode': 'brightness_alpha', 'opaque_px': int((al > .5).sum())}


# ------------------------------------------------------------------ alpha cleanup
def alpha_cleanup(rgba, kind, stray_max=3):
    rep = {}
    a = rgba[..., 3]
    if kind == 'sprite':                                   # pixel art: hard alpha, crisp pixel edges
        semi = (a > 0) & (a < 255)
        rep['semi_to_hard_px'] = int(semi.sum())
        rgba[..., 3] = np.where(a >= 128, 255, 0)
        rgba[rgba[..., 3] == 0] = 0                       # straight alpha, clean RGB under transparent px
    else:
        rgba[a < 6] = 0                                   # transparent noise
    op = rgba[..., 3] > 0
    lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    sizes = ndimage.sum(op, lab, range(1, n + 1)) if n else []
    removed = 0
    if n:
        big = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > stray_max])
        near = ndimage.binary_dilation(big, iterations=2)
        for i, s in enumerate(sizes):
            if s <= stray_max:
                m = lab == i + 1
                if not (m & near).any():                  # isolated speck far from any real part -> noise
                    rgba[m] = 0; removed += int(s)
    rep['stray_px_removed'] = removed
    rep['components'] = int(n)
    return rgba, rep


# ------------------------------------------------------------------ segmentation
def cells_from_layout(A, W, H):
    lay = A.get('layout', 'h'); n = A['frames']
    m, sp = A.get('margin', 0), A.get('spacing', 0)
    if lay in ('h', 'v', 'grid'):
        rows = A.get('rows', 1 if lay == 'h' else n if lay == 'v' else None)
        cols = A.get('cols', n if lay == 'h' else 1 if lay == 'v' else None)
        if rows is None or cols is None: raise Reject(A['id'], 'grid layout needs rows and cols')
        cw = A.get('cell', [None, None])[0] or (W - 2 * m - (cols - 1) * sp) / cols
        ch = A.get('cell', [None, None])[1] or (H - 2 * m - (rows - 1) * sp) / rows
        if cw != int(cw) or ch != int(ch):
            raise Reject(A['id'], f'sheet {W}x{H} does not divide into {cols}x{rows} cells (margin {m}, spacing {sp})')
        cw, ch = int(cw), int(ch)
        order = [(r, c) for r in range(rows) for c in range(cols)] if A.get('order', 'row') == 'row' \
            else [(r, c) for c in range(cols) for r in range(rows)]
        return [(m + c * (cw + sp), m + r * (ch + sp), cw, ch) for r, c in order], (cw, ch)
    raise Reject(A['id'], f'unknown layout {lay}')


def auto_cells(A, op):
    """Loose single-row sheets (generator output): one figure per column run; must equal the frame count."""
    cols = op.sum(0) > 0
    runs, i, W = [], 0, len(cols)
    while i < W:
        if cols[i]:
            j = i
            while j < W and cols[j]: j += 1
            runs.append([i, j]); i = j
        else: i += 1
    merged = []
    for s, e in runs:
        if merged and s - merged[-1][1] < A.get('join_gap', 4): merged[-1][1] = e
        else: merged.append([s, e])
    merged = [r for r in merged if op[:, r[0]:r[1]].sum() > A.get('min_px', 40)]
    if len(merged) != A['frames']:
        raise Reject(A['id'], f'auto layout found {len(merged)} figures, manifest says {A["frames"]} '
                              '(touching/overlapping frames or missing frames)')
    H = op.shape[0]
    return [(s, 0, e - s, H) for s, e in merged], None


def check_isolation(A, op, cells):
    """Every connected component must lie inside exactly one cell; gutters must be empty."""
    lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    owner = np.zeros(op.shape, np.int32)
    for k, (x, y, w, h) in enumerate(cells): owner[y:y + h, x:x + w] = k + 1
    bad, gutter = [], 0
    for L, sl in enumerate(ndimage.find_objects(lab), 1):
        m = lab[sl] == L
        ow = set(np.unique(owner[sl][m])) - {0}
        if 0 in set(np.unique(owner[sl][m])): gutter += int((owner[sl][m] == 0).sum())
        if len(ow) > 1: bad.append(sorted(int(o) - 1 for o in ow))
    if bad:
        raise Reject(A['id'], f'component crosses frame boundary between frames {bad[:4]} (cross-frame contamination)')
    if gutter:
        raise Reject(A['id'], f'{gutter} opaque px in gutters/margins outside every frame cell')


# ------------------------------------------------------------------ per-frame analysis
def bbox(op):
    ys, xs = np.where(op)
    if not len(ys): return None
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def main_body(op):
    """largest 8-connected component plus anything within 3 px of it (hair strands, weapon tips)."""
    lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n <= 1: return op
    sz = ndimage.sum(op, lab, range(1, n + 1)); big = lab == (int(np.argmax(sz)) + 1)
    near = ndimage.binary_dilation(big, iterations=3)
    keep = np.isin(lab, np.unique(lab[near & op]))
    return keep & op


def detached(op, min_gap=6, max_frac=.01):
    """small components farther than min_gap px from the main body: possible stray fragments."""
    lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n <= 1: return []
    sz = ndimage.sum(op, lab, range(1, n + 1)); top = sz.max()
    big = lab == (int(np.argmax(sz)) + 1)
    dist = ndimage.distance_transform_edt(~big)
    out = []
    for i, s_ in enumerate(sz):
        m = lab == i + 1
        if s_ < top * max_frac and dist[m].min() > min_gap:
            ys, xs = np.where(m); out.append({'px': int(s_), 'at': [int(xs.mean()), int(ys.mean())], 'gap': int(dist[m].min())})
    return out


def edge_fragments(op, max_frac=.02, max_px=40):
    """detached components that touch the frame edge: almost always a piece of the neighbouring row/column
    of the source sheet (cross-frame contamination). Returns list of (mask, info)."""
    lab, n = ndimage.label(op, structure=np.ones((3, 3)))
    if n <= 1: return []
    sz = ndimage.sum(op, lab, range(1, n + 1)); top = sz.max(); bigL = int(np.argmax(sz)) + 1
    big = lab == bigL; dist = ndimage.distance_transform_edt(~big); out = []
    for i, s_ in enumerate(sz):
        if i + 1 == bigL or s_ >= top * max_frac or s_ > max_px: continue
        m = lab == i + 1
        ys, xs = np.where(m)
        e = 2
        if (ys.min() <= e or xs.min() <= e or ys.max() >= op.shape[0] - 1 - e or xs.max() >= op.shape[1] - 1 - e) and dist[m].min() > 4:
            out.append((m, {'px': int(s_), 'at': [int(xs.mean()), int(ys.mean())]}))
    return out


def foot_of(op):
    op = main_body(op)
    b = bbox(op)
    if not b: return None
    y1 = b[3]
    xs = np.where(op[max(0, y1 - 6):y1].any(0))[0]
    return float(np.median(xs)), y1


# ------------------------------------------------------------------ process
def process_asset(A, base):
    aid = A['id']; kind = A.get('kind', 'sprite'); log = {'id': aid, 'status': 'PROCESSING', 'steps': []}
    src = os.path.join(base, A['src']) if not os.path.isabs(A['src']) else A['src']
    info, rgba = inspect(src); log['raw'] = info; log['steps'].append('inspect')
    bgk, ev = detect_bg(rgba)
    want = A.get('bg', 'auto')
    if want != 'auto' and want != 'mask' and bgk != want:
        raise Reject(aid, f'manifest says background "{want}" but border looks "{bgk}" {ev}', 'NEEDS_REVISION')
    bgk = want if want != 'auto' else bgk
    log['background'] = {'type': bgk, 'evidence': ev}
    if bgk == 'unknown': raise Reject(aid, f'background type not recognised {ev}', 'NEEDS_REVISION')
    if bgk == 'black' and kind != 'vfx': raise Reject(aid, 'black background is allowed for additive VFX only')
    if bgk in KEYS:
        rgba, r = remove_key(rgba, bgk, A.get('tol', 110), A.get('strict', 40)); log['bg_removal'] = r
        if r['ambiguous_px'] > A.get('ambiguous_max', 0):
            log['warnings'] = log.get('warnings', []) + [f'{r["ambiguous"]} enclosed key-like regions kept ({r["ambiguous_px"]} px): visual review']
        if r['enclosed_pure'] and not A.get('holes_ok', True):
            raise Reject(aid, 'pure key colour enclosed by the character: cannot tell costume from background', 'NEEDS_REVISION')
    elif bgk == 'black':
        rgba, r = remove_black(rgba); log['bg_removal'] = r
    elif bgk == 'mask':
        m = np.array(Image.open(os.path.join(base, A['mask'])).convert('L')).astype(np.int32)
        if m.shape != rgba.shape[:2]: raise Reject(aid, 'alpha mask size differs from image')
        rgba[..., 3] = m; log['bg_removal'] = {'mode': 'explicit_mask'}
    log['steps'].append('background_removal')
    rgba, r = alpha_cleanup(rgba, kind, A.get('stray_max', 3)); log['alpha_cleanup'] = r
    log['steps'] += ['alpha_cleanup', 'edge_cleanup']
    op = rgba[..., 3] > 0
    H, W = op.shape
    if A.get('layout', 'h') == 'auto': cells, _ = auto_cells(A, op)
    else: cells, _ = cells_from_layout(A, W, H)
    if len(cells) < A['frames']: raise Reject(aid, f'{len(cells)} cells for {A["frames"]} frames')
    cells = cells[:A['frames']]
    check_isolation(A, op, cells)
    log['steps'].append('segmentation')
    frames = []
    for k, (x, y, w, h) in enumerate(cells):
        c = rgba[y:y + h, x:x + w]; o = c[..., 3] > 0
        if not o.any(): raise Reject(aid, f'frame {k} is empty')
        if A.get('layout') != 'auto':
            edge = o[0].any() or o[-1].any() or o[:, 0].any() or o[:, -1].any()
            if edge and kind == 'sprite': log.setdefault('warnings', []).append(f'frame {k} touches its cell edge (possible clipping)')
        frames.append(c)
    # pivot alignment: shared ground line per row; airborne frames keep their lift
    feet = [foot_of(f[..., 3] > 0) for f in frames]
    if A.get('layout') == 'auto':
        ground = max(f[1] for f in feet)
        bbs = [bbox(f[..., 3] > 0) for f in frames]
        left = max(int(feet[k][0]) - bbs[k][0] for k in range(len(frames)))
        right = max(bbs[k][2] - int(feet[k][0]) for k in range(len(frames)))
        top = max(ground - bbs[k][1] for k in range(len(frames)))
        cw, ch = left + right + 4, top + 4
        ax, ay = left + 2, top + 2
        out = []
        for k, f in enumerate(frames):
            cv = np.zeros((ch, cw, 4), np.int32); b = bbs[k]
            ox = ax - (int(feet[k][0]) - b[0]); oy = ay - (ground - b[1])
            cv[oy:oy + b[3] - b[1], ox:ox + b[2] - b[0]] = f[b[1]:b[3], b[0]:b[2]]
            out.append(cv)
        frames = out
    else:
        ch, cw = frames[0].shape[:2]
        if isinstance(A.get('pivot'), list): ax, ay = A['pivot']
        else:
            ax = int(round(np.median([f[0] for f in feet]))); ay = int(max(f[1] for f in feet))
    log['steps'].append('pivot_alignment')
    # scale normalization (pixel density): only integer up-scales or box down-scales, never stretching
    k = 1.0
    if A.get('target_height') or A.get('scale_class'):
        tgt = A.get('target_height') or REF_HEIGHT * SCALE_CLASS[A['scale_class']]
        mh = A.get('measured_height') or ay - min(bbox(f[..., 3] > 0)[1] for f in frames)
        k = tgt / mh
        if abs(k - 1) > .02:
            if k > 1 and abs(k - round(k)) > .02:
                log.setdefault('warnings', []).append(f'non-integer upscale {k:.2f} refused; kept native size, render scale stored')
                log['render_scale'] = round(k, 3); k = 1.0
            else:
                nw, nh = max(1, round(cw * k)), max(1, round(ch * k))
                rs = Image.NEAREST if k > 1 else Image.BOX
                frames = [np.array(Image.fromarray(f.astype(np.uint8), 'RGBA').resize((nw, nh), rs)).astype(np.int32) for f in frames]
                if kind == 'sprite':
                    for f in frames: f[..., 3] = np.where(f[..., 3] >= 128, 255, 0); f[f[..., 3] == 0] = 0
                cw, ch, ax, ay = nw, nh, round(ax * k), round(ay * k)
    log['scale'] = round(k, 4); log['steps'].append('scale_normalization')
    strip = np.concatenate(frames, 1).astype(np.uint8)
    meta = {'src': os.path.basename(A['out']), 'fw': int(cw), 'fh': int(ch), 'ax': int(ax), 'ay': int(ay),
            'frames': len(frames), 'fps': A.get('fps', 10), 'loop': bool(A.get('loop', False))}
    if 'impact' in A: meta['impact'] = A['impact']
    if kind == 'vfx': meta['blend'] = A.get('blend', 'add' if bgk == 'black' else 'normal')
    meta['filter'] = 'nearest' if kind in ('sprite', 'vfx_pixel') else 'linear'
    trims = []
    for f in frames:
        b = bbox(f[..., 3] > 0); trims.append(list(b) if b else None)
    meta['trim'] = trims
    out = os.path.join(ROOT, A['out'])
    safe_write(out, lambda p: Image.fromarray(strip, 'RGBA').save(p, optimize=True))
    log['out'] = rel(out); log['meta'] = meta
    q = qc_strip(out, meta, kind, aid)
    log['qc'] = q
    log['status'] = 'TECHNICAL_QC' if all(v['result'] != 'FAIL' for v in q.values()) else 'NEEDS_REVISION'
    if log['status'] == 'TECHNICAL_QC': log['status'] = 'VISUAL_QC'   # technical passed; awaiting human visual approval
    return log


# ------------------------------------------------------------------ technical QC
def R(res, detail=''): return {'result': res, 'detail': detail}


def qc_strip(path, a, kind='sprite', aid=None, loop_jitter_px=2, forbid_green=False):
    """Technical QC for one animation strip (installed or freshly processed). Returns {check: {result, detail}}."""
    q = {}
    try:
        with Image.open(path) as im: im.verify()
        q['file_integrity'] = R('PASS', sha(path))
    except Exception as e:
        return {'file_integrity': R('FAIL', str(e))}
    im = Image.open(path); arr = np.array(im.convert('RGBA')).astype(np.int32)
    H, W = arr.shape[:2]; n, fw, fh = a['frames'], a['fw'], a['fh']
    q['dimensions'] = R('PASS' if (W == n * fw and H == fh) else 'FAIL', f'{W}x{H} vs {n}x{fw} by {fh}')
    if q['dimensions']['result'] == 'FAIL': return q
    q['alpha_channel'] = R('PASS' if (im.mode in ('RGBA', 'LA') or 'transparency' in im.info) else 'FAIL', im.mode)
    al = arr[..., 3]; op = al > 0
    fr = [arr[:, k * fw:(k + 1) * fw] for k in range(n)]
    empties = [k for k, f in enumerate(fr) if not (f[..., 3] > 0).any()]
    q['frame_count'] = R('PASS' if not empties else 'FAIL', f'{n} frames' + (f', empty: {empties}' if empties else ''))
    q['empty_frames'] = R('PASS' if not empties else 'FAIL', str(empties))
    hs = [hashlib.md5(f.tobytes()).hexdigest() for f in fr]
    dup = [k for k in range(1, n) if hs[k] == hs[k - 1]]
    q['duplicate_frames'] = R('PASS' if not dup else 'WARN', f'identical to previous: {dup}' if dup else 'none')
    # background residue: visible (alpha>=16) pure-key px; invisible key-coloured noise (alpha<16) reported separately
    rgb = arr[..., :3]
    keyc = (((rgb[..., 1] > 200) & (rgb[..., 0] < 60) & (rgb[..., 2] < 60)) |
            ((rgb[..., 0] > 200) & (rgb[..., 2] > 200) & (rgb[..., 1] < 60)))
    vis = int((keyc & (al >= 16)).sum()); noise = int(((al > 0) & (al < 8)).sum())
    q['background_residue'] = R('PASS' if vis <= 2 else 'FAIL', f'{vis} visible pure-key px')
    q['transparent_noise'] = R('PASS' if noise == 0 else 'WARN', f'{noise} px with alpha<8 ({int((keyc & (al < 16)).sum())} key-coloured): invisible with nearest filtering, cleaned in atlas')
    # edge spill: boundary pixels whose hue is chroma-key-like
    edge = op & ndimage.binary_dilation(~op)
    g_sp = (rgb[..., 1] - np.maximum(rgb[..., 0], rgb[..., 2]) > 60)
    m_sp = (np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1] > 80)
    sp = int((edge & (g_sp | m_sp)).sum()); tot = int(edge.sum()) or 1
    q['edge_color_spill'] = R('PASS' if sp / tot < .01 else 'FAIL', f'{sp}/{tot} edge px key-tinted ({sp / tot:.2%})')
    if forbid_green:   # character palette has no green: any green-hued visible pixel is key residue
        gh = int((op & (al >= 16) & ((rgb[..., 1] - np.maximum(rgb[..., 0], rgb[..., 2])) > 40)).sum())
        q['green_hue_residue'] = R('PASS' if gh == 0 else 'FAIL', f'{gh} visible green-hued px (palette has no green)')
    semi = int(((al > 0) & (al < 255)).sum())
    if kind == 'sprite':
        q['semi_transparent_px'] = R('PASS' if semi == 0 else 'WARN', f'{semi} px (pixel-art sprites should be hard alpha)')
    # halo: semi-transparent edge px that are near black/white
    lum = rgb.mean(-1)
    halo = int((edge & (al < 255) & ((lum < 24) | (lum > 235))).sum())
    q['halo'] = R('PASS' if halo / tot < .02 else 'WARN', f'{halo} semi-transparent near-black/white edge px')
    # clipped elements: opaque px on the frame border
    clip = [k for k, f in enumerate(fr) if (f[0, :, 3] > 0).any() or (f[:, 0, 3] > 0).any() or (f[:, -1, 3] > 0).any()]
    q['clipped_elements'] = R('PASS' if not clip else 'WARN', f'frames touching frame edge: {clip}' if clip else 'none')
    # cross-frame contamination: components touching a seam on both sides
    seam = [k for k in range(1, n) if ((fr[k - 1][:, -1, 3] > 0) & (fr[k][:, 0, 3] > 0)).any()]
    q['cross_frame_contamination'] = R('PASS' if not seam else 'FAIL', f'seams: {seam}' if seam else 'none')
    if kind == 'vfx':
        q['frame_offset'] = R('INFO', f'VFX anchor ({a["ax"]},{a["ay"]}) in {fw}x{fh} (may sit outside the cell: ground anchor)')
    else:
        # pivot consistency: grounded frames near ay; loops: upper-body centroid drift (legs move, torso should not)
        feet = [foot_of(f[..., 3] > 0) for f in fr]
        dy = [round(ft[1] - a['ay'], 1) for ft in feet if ft]
        if a.get('loop'):
            cx = []
            for f in fr:
                o = f[..., 3] > 0; b = bbox(o)
                up = o[b[1]:b[1] + max(1, (b[3] - b[1]) // 2)]
                cx.append(float(np.where(up)[1].mean()))
            jx = max(cx) - min(cx); jy = max(dy) - min(dy)
            q['pivot_consistency'] = R('PASS' if jx <= 6 and jy <= 3 else 'WARN', f'loop torso drift x {jx:.1f}px, foot y {jy:.0f}px')
        else:
            g = sum(1 for v in dy if abs(v) <= 4)
            q['pivot_consistency'] = R('PASS' if g >= 1 else 'WARN', f'{g}/{n} frames grounded within 4px of ay (others airborne/lunge)')
        hts = [bbox(f[..., 3] > 0) for f in fr]; hts = [b[3] - b[1] for b in hts if b]
        if a.get('loop') and hts:
            q['scale_stability'] = R('PASS' if (max(hts) - min(hts)) / max(hts) < .08 else 'WARN', f'bbox height {min(hts)}..{max(hts)} px')
        q['frame_offset'] = R('PASS' if 0 <= a['ax'] <= fw and 0 <= a['ay'] <= fh else 'FAIL', f'anchor ({a["ax"]},{a["ay"]}) in {fw}x{fh}')
    if kind != 'vfx':
        ef = {k: [i for _, i in edge_fragments(f[..., 3] > 16)] for k, f in enumerate(fr)}
        ef = {k: v for k, v in ef.items() if v}
        q['edge_fragments'] = R('PASS' if not ef else 'FAIL', 'none' if not ef else
                                '; '.join(f'frame {k}: ' + ', '.join(f'{d["px"]}px at {d["at"]}' for d in v) for k, v in ef.items()) +
                                ' (detached piece touching the frame edge = neighbouring cell bleed)')
        det = {k: d for k, f in enumerate(fr) for d in [detached(f[..., 3] > 16)] if d}
        q['detached_fragments'] = R('PASS' if not det else 'WARN', 'none' if not det else
                                    '; '.join(f'frame {k}: ' + ', '.join(f'{d["px"]}px at {d["at"]} gap {d["gap"]}px' for d in v[:3]) for k, v in det.items()))
    q['memory_bytes'] = R('INFO', f'{W * H * 4} bytes RGBA decoded')
    q['texture_bleeding'] = R('NOT RUN', 'checked on the atlas (atlas command)')
    q['atlas_padding'] = R('NOT RUN', 'checked on the atlas (atlas command)')
    return q


def forms_of(cid):
    fj = os.path.join(ROOT, 'art', cid, 'forms.json')
    return json.load(open(fj)) if os.path.exists(fj) else []


def cmd_qc(cid, out=None):
    rep = {'character': cid, 'anims': {}}
    tot = {'PASS': 0, 'FAIL': 0, 'WARN': 0, 'NOT RUN': 0, 'INFO': 0}
    for fi, F in enumerate(forms_of(cid)):
        base = os.path.join(ROOT, F['base'])
        for name, a in F['anims'].items():
            p = os.path.join(base, a['src'])
            q = qc_strip(p, a, 'sprite')
            rep['anims'][f'{["base", "evo", "max"][fi]}.{name}'] = q
            for v in q.values(): tot[v['result']] = tot.get(v['result'], 0) + 1
        for vk, v in (F.get('vfx') or {}).items():
            p = os.path.join(base, v['src']) if isinstance(v, dict) and 'src' in v else None
            if p and 'fw' in v:
                q = qc_strip(p, dict(v, ax=v.get('ax', v['fw'] // 2), ay=v.get('ay', v['fh'] // 2), frames=v.get('frames', 1)), 'vfx')
                rep['anims'][f'{["base", "evo", "max"][fi]}.vfx.{vk}'] = q
                for x in q.values(): tot[x['result']] = tot.get(x['result'], 0) + 1
    rep['totals'] = tot
    if out:
        os.makedirs(out, exist_ok=True)
        json.dump(rep, open(os.path.join(out, f'{cid}_technical_qc.json'), 'w'), indent=1)
    return rep


# ------------------------------------------------------------------ atlas
def pack_shelves(rects, width, pad):
    """rects: list of (key, w, h) -> {key: (x, y)}, height. Shelf packer, tallest first."""
    order = sorted(rects, key=lambda r: -r[2]); pos = {}; x = y = sh = 0
    for k, w, h in order:
        if x + w + pad * 2 > width: x = 0; y += sh; sh = 0
        pos[k] = (x + pad, y + pad); x += w + pad * 2; sh = max(sh, h + pad * 2)
    return pos, y + sh


def cmd_atlas(cid, out=None, pad=2, extrude=1, width=2048):
    """Trimmed atlas per form. Metadata keeps source size, trim offset and anchor so the renderer can
    rebuild each full frame exactly (no positional jitter from trimming)."""
    out = out or os.path.join(ROOT, 'art', cid, 'atlas')
    res = {}
    for fi, F in enumerate(forms_of(cid)):
        form = ['base', 'evo', 'max'][fi]; base = os.path.join(ROOT, F['base'])
        items, rects = {}, []; noise_fixed = 0; frag_log = []
        for name, a in F['anims'].items():
            arr = np.array(Image.open(os.path.join(base, a['src'])).convert('RGBA'))
            for k in range(a['frames']):
                f = arr[:, k * a['fw']:(k + 1) * a['fw']]
                f = f.copy(); nz = (f[..., 3] > 0) & (f[..., 3] < 8); f[nz] = 0; f[f[..., 3] == 0] = 0
                noise_fixed += int(nz.sum())
                for m, inf in edge_fragments(f[..., 3] > 16):
                    m = ndimage.binary_dilation(m, iterations=1) & (f[..., 3] > 0) & ~ndimage.binary_dilation(main_body(f[..., 3] > 16), iterations=1)
                    f[m] = 0; frag_log.append(dict(inf, frame=f'{name}/{k}'))
                b = bbox(f[..., 3] > 0) or (0, 0, 1, 1)
                key = f'{name}/{k}'
                items[key] = (f[b[1]:b[3], b[0]:b[2]], b, a)
                rects.append((key, b[2] - b[0] + extrude * 2, b[3] - b[1] + extrude * 2))
        pos, h = pack_shelves(rects, width, pad)
        H = 1 << max(0, (h - 1).bit_length())
        atl = np.zeros((H, width, 4), np.uint8); meta = {'image': f'{form}.png', 'size': [width, H], 'pad': pad, 'extrude': extrude, 'anims': {}, 'frames': {}}
        owner = np.zeros((H, width), np.int32); keys = list(items)
        for idx, key in enumerate(keys):
            img, b, a = items[key]; x, y = pos[key]; w, hh = img.shape[1], img.shape[0]
            ex = np.pad(img, ((extrude, extrude), (extrude, extrude), (0, 0)), mode='edge')   # edge extrusion
            atl[y:y + hh + 2 * extrude, x:x + w + 2 * extrude] = ex
            owner[y:y + hh + 2 * extrude, x:x + w + 2 * extrude] = idx + 1
            meta['frames'][key] = {'x': x + extrude, 'y': y + extrude, 'w': w, 'h': hh, 'ox': b[0], 'oy': b[1]}
            nm = key.split('/')[0]
            meta['anims'].setdefault(nm, {k2: a[k2] for k2 in a if k2 != 'src'})
        # texture bleeding check: sample a 1px ring outside each extruded rect: must be empty or another rect's own padding-free space
        bleed = 0
        for idx, key in enumerate(keys):
            fm = meta['frames'][key]; x0, y0 = fm['x'] - extrude, fm['y'] - extrude
            x1, y1 = fm['x'] + fm['w'] + extrude, fm['y'] + fm['h'] + extrude
            ring = owner[max(0, y0 - pad):min(H, y1 + pad), max(0, x0 - pad):min(width, x1 + pad)]
            bleed += int(((ring != 0) & (ring != idx + 1)).sum())
        # round-trip: rebuild every frame from the atlas and compare with the source strip
        mism = 0
        for key in keys:
            img, b, a = items[key]; fm = meta['frames'][key]
            if not np.array_equal(atl[fm['y']:fm['y'] + fm['h'], fm['x']:fm['x'] + fm['w']], img): mism += 1
        p = os.path.join(out, f'{form}.png')
        safe_write(p, lambda pp: Image.fromarray(atl, 'RGBA').save(pp, optimize=True))
        safe_write(os.path.join(out, f'{form}.json'), lambda pp: json.dump(meta, open(pp, 'w'), separators=(',', ':')))
        src_bytes = sum(os.path.getsize(os.path.join(base, a['src'])) for a in F['anims'].values())
        res[form] = {'frames': len(keys), 'size': [width, H], 'texture_bleeding': R('PASS' if bleed == 0 else 'FAIL', f'{bleed} foreign px within padding'),
                     'atlas_padding': R('PASS' if pad >= 2 and extrude >= 1 else 'WARN', f'pad {pad}, extrude {extrude}'),
                     'roundtrip': R('PASS' if mism == 0 else 'FAIL', f'{mism} frames differ after rebuild'),
                     'files': f'{len(F["anims"])} strips -> 1 atlas', 'noise_px_cleaned': noise_fixed, 'edge_fragments_removed': frag_log, 'bytes': [src_bytes, os.path.getsize(p)],
                     'decoded_bytes': [sum(a['fw'] * a['fh'] * a['frames'] * 4 for a in F['anims'].values()), width * H * 4]}
    return res


# ------------------------------------------------------------------ visual QC
def bg_plate(kind, w, h):
    if kind == 'white': return np.full((h, w, 3), 255, np.uint8)
    if kind == 'black': return np.zeros((h, w, 3), np.uint8)
    if kind == 'grey': return np.full((h, w, 3), 128, np.uint8)
    y = np.linspace(0, 1, h)[:, None]
    if kind == 'day':
        top, bot = np.array([120, 190, 255]), np.array([226, 214, 170])
    else:
        top, bot = np.array([10, 14, 40]), np.array([40, 34, 70])
    img = (top * (1 - y[..., None]) + bot * y[..., None]).repeat(w, 1)
    img[int(h * .78):] = (np.array([120, 96, 70]) if kind == 'day' else np.array([34, 30, 48]))
    return img.astype(np.uint8)


def comp(bg, fr, x, y):
    h, w = fr.shape[:2]; a = fr[..., 3:4] / 255.0
    reg = bg[y:y + h, x:x + w].astype(np.float32)
    bg[y:y + h, x:x + w] = (reg * (1 - a) + fr[..., :3] * a).astype(np.uint8)


def cmd_visual(cid, out, anims=('idle', 'attack', 'skill', 'skill2', 'hit', 'dash'), scale=2):
    os.makedirs(out, exist_ok=True); made = []
    F = forms_of(cid)
    for fi, Fm in enumerate(F):
        form = ['base', 'evo', 'max'][fi]; base = os.path.join(ROOT, Fm['base'])
        for name in anims:
            a = Fm['anims'].get(name)
            if not a: continue
            arr = np.array(Image.open(os.path.join(base, a['src'])).convert('RGBA'))
            fr = [arr[:, k * a['fw']:(k + 1) * a['fw']] for k in range(a['frames'])]
            rows = []
            for kind in ('white', 'black', 'grey', 'day', 'night'):
                plate = bg_plate(kind, a['fw'] * a['frames'] + 8 * (a['frames'] + 1), a['fh'] + 16)
                for k, f in enumerate(fr): comp(plate, f, 8 + k * (a['fw'] + 8), 8)
                # anchor cross in red
                for k in range(a['frames']):
                    cx, cy = 8 + k * (a['fw'] + 8) + a['ax'], 8 + a['ay']
                    plate[max(0, cy - 1):cy + 1, max(0, cx - 4):cx + 4] = (255, 40, 40)
                rows.append(plate)
            sheet = np.concatenate(rows, 0)
            Image.fromarray(sheet).resize((sheet.shape[1] * scale // 2, sheet.shape[0] * scale // 2), Image.NEAREST).save(os.path.join(out, f'{cid}_{form}_{name}_sheet.png'))
            # animated previews at 0.25x / 1x / 2x on the night plate (GIF timing)
            for sp in (0.25, 1, 2):
                imgs = []
                for f in fr:
                    p = bg_plate('night', a['fw'] + 16, a['fh'] + 16); comp(p, f, 8, 8)
                    imgs.append(Image.fromarray(p).resize(((a['fw'] + 16) * scale, (a['fh'] + 16) * scale), Image.NEAREST))
                dur = int(1000 / (a['fps'] * sp))
                imgs[0].save(os.path.join(out, f'{cid}_{form}_{name}_{sp}x.gif'), save_all=True, append_images=imgs[1:], duration=dur, loop=0, disposal=2)
            made.append(f'{form}.{name}')
    return made


# ------------------------------------------------------------------ status registry
def set_status(cid, aid, status, note=''):
    assert status in STATUSES
    p = os.path.join(ROOT, 'assets_status', f'{cid}.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    reg = json.load(open(p)) if os.path.exists(p) else {}
    prev = reg.get(aid, {}).get('status')
    if prev == 'REJECTED' and status in ('APPROVED', 'INTEGRATED'):
        raise Reject(aid, 'REJECTED assets are never re-used automatically; re-import a revised RAW')
    reg[aid] = {'status': status, 'note': note}
    json.dump(reg, open(p, 'w'), indent=1, ensure_ascii=False)


def cmd_process(manifest, only=None):
    M = json.load(open(manifest)); base = os.path.dirname(os.path.abspath(manifest))
    cid = M.get('character', 'misc'); logs = []
    for A in M['assets']:
        if only and A['id'] != only: continue
        try:
            lg = process_asset(A, base)
        except Reject as e:
            lg = {'id': A['id'], 'status': e.status, 'error': e.why}
        logs.append(lg)
        try: set_status(cid, A['id'], lg['status'], lg.get('error', ''))
        except Reject as e: lg['status_error'] = e.why
    rep_dir = os.path.join(ROOT, 'assets_status', 'reports'); os.makedirs(rep_dir, exist_ok=True)
    json.dump(logs, open(os.path.join(rep_dir, f'{cid}_import.json'), 'w'), indent=1)
    return logs


def main(argv):
    if len(argv) < 3: print(__doc__); return 2
    cmd, arg = argv[1], argv[2]
    opt = {argv[i][2:]: argv[i + 1] for i in range(3, len(argv) - 1) if argv[i].startswith('--')}
    if cmd == 'process':
        for lg in cmd_process(arg, opt.get('only')):
            print(lg['id'], lg['status'], lg.get('error', ''), '; '.join(lg.get('warnings', [])))
    elif cmd == 'qc':
        r = cmd_qc(arg, opt.get('out')); print(json.dumps(r['totals']))
        for k, q in r['anims'].items():
            bad = {c: v['detail'] for c, v in q.items() if v['result'] in ('FAIL', 'WARN')}
            if bad: print(' ', k, bad)
    elif cmd == 'atlas':
        print(json.dumps(cmd_atlas(arg, opt.get('out')), indent=1))
    elif cmd == 'visual':
        print(cmd_visual(arg, opt['out']))
    else:
        print(__doc__); return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
