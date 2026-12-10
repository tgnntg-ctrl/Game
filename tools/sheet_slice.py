"""Slice a Gemini grid sheet (green character sheet or black effects sheet) into per-row frame strips.
usage: python3 -I tools/sheet_slice.py <sheet> <rows> <cols> <green|black> <out_dir> <prefix>
Writes <prefix>_r<k>.png strips (frames side by side, transparent, common cell size, feet on one baseline)
plus <prefix>.json with per-row frame size and per-frame anchors."""
import sys, json, os
import numpy as np
from PIL import Image

def alpha_of(a, mode):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if mode == 'green':
        gn = g - np.maximum(r, b)                       # greenness
        al = np.clip((150 - gn) / 110, 0, 1)            # ramp 40..150
        rgb = a.copy(); m = gn > 0
        rgb[..., 1] = np.where(m, np.maximum(r, b) + np.clip(gn - 40, 0, 0) , g)  # despill
        return rgb, al
    v = a.max(-1) / 255.0                               # black bg: brightness = alpha (additive)
    al = np.clip((v - .06) / .5, 0, 1)
    rgb = np.where(al[..., None] > 0, np.clip(a / np.maximum(al[..., None], 1e-3), 0, 255), 0)
    return rgb, al

def runs(mask, n, minlen):
    """split a 1-D occupancy mask into n runs: take runs, merge smallest gaps until n remain."""
    idx = np.where(mask)[0]
    if not len(idx): return None
    rs, s = [], idx[0]
    for p, q in zip(idx[:-1], idx[1:]):
        if q - p > 1: rs.append([s, p + 1]); s = q
    rs.append([s, idx[-1] + 1])
    rs = [r for r in rs if r[1] - r[0] >= minlen] or rs
    while len(rs) > n:
        gaps = [rs[i + 1][0] - rs[i][1] for i in range(len(rs) - 1)]
        i = int(np.argmin(gaps)); rs[i:i + 2] = [[rs[i][0], rs[i + 1][1]]]
    return rs if len(rs) == n else None

def bands(occ, n, size):
    r = runs(occ, n, size * .01)
    if r: return r, 'detected'
    e = np.linspace(0, size, n + 1).astype(int)          # fallback: uniform grid
    return [[e[i], e[i + 1]] for i in range(n)], 'uniform'

def main(path, R, C, mode, out, prefix):
    a = np.array(Image.open(path).convert('RGB')).astype(float)
    H, W = a.shape[:2]
    rgb, al = alpha_of(a, mode)
    fg = al > .5
    thr = 2 if mode == 'green' else 1
    rowb, how_r = bands(fg.sum(1) > thr, R, H)
    os.makedirs(out, exist_ok=True); meta = {'sheet': os.path.basename(path), 'rows': []}
    for ri, (y0, y1) in enumerate(rowb):
        band = fg[y0:y1]
        colb, how_c = bands(band.sum(0) > thr, C, W)
        crops = []
        for x0, x1 in colb:
            m = band[:, x0:x1]
            ys, xs = np.where(m)
            if not len(ys): crops.append(None); continue
            # drop specks (< 0.2% of the frame's opaque pixels), e.g. the generator's corner watermark
            cy0, cy1, cx0, cx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            crops.append((y0 + cy0, y0 + cy1, x0 + cx0, x0 + cx1))
        ok = [c for c in crops if c]
        fh = max(c[1] - c[0] for c in ok) + 8; fw = max(c[3] - c[2] for c in ok) + 8
        strip = np.zeros((fh, fw * C, 4), np.uint8); anchors = []
        for k, c in enumerate(crops):
            if not c: anchors.append(None); continue
            cy0, cy1, cx0, cx1 = c
            px = np.dstack([rgb[cy0:cy1, cx0:cx1], al[cy0:cy1, cx0:cx1] * 255]).clip(0, 255).astype(np.uint8)
            h, w = cy1 - cy0, cx1 - cx0
            if mode == 'green': oy = fh - 4 - h                # feet on the baseline
            else: oy = (fh - h) // 2                           # effects centered
            # horizontal: center of mass of the bottom 15% (feet) for characters, bbox center for effects
            if mode == 'green':
                fb = al[cy1 - max(1, h // 7):cy1, cx0:cx1] > .5
                fx = int(np.where(fb)[1].mean()) if fb.any() else w // 2
            else: fx = w // 2
            ox = fw // 2 - fx; ox = max(0, min(fw - w, ox))
            strip[oy:oy + h, k * fw + ox:k * fw + ox + w] = px
            anchors.append([int(ox + fx), int(fh - 4)])
        Image.fromarray(strip).save(f'{out}/{prefix}_r{ri + 1}.png')
        meta['rows'].append({'row': ri + 1, 'fw': int(fw), 'fh': int(fh), 'frames': C, 'anchors': anchors,
                             'rows_by': how_r, 'cols_by': how_c})
        print(f'row {ri + 1}: {how_r}/{how_c} frame {fw}x{fh}')
    json.dump(meta, open(f'{out}/{prefix}.json', 'w'), indent=1)

if __name__ == '__main__':
    a = sys.argv; main(a[1], int(a[2]), int(a[3]), a[4], a[5], a[6])
