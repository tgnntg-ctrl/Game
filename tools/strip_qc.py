"""QC for one green-screen animation strip (paste into ChatGPT's Python tool, or run locally).
usage: python3 -I tools/strip_qc.py <file.png> <expected_frames> [loop]
Checks what a generator CAN control: separate figures, gaps between them, flat green background,
similar size across frames. Exact pixel positions are NOT required: the game's pipeline
re-aligns baseline, scale and anchors automatically."""
import sys
import numpy as np
from PIL import Image

def qc(path, n, strict_feet=False):
    a = np.array(Image.open(path).convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    fg = (g - np.maximum(r, b)) < 60                     # not green = character
    bg = ~fg
    bg_pure = float(np.mean((r[bg] < 60) & (g[bg] > 200) & (b[bg] < 60)))
    cols = fg.sum(0) > 2
    runs, i, W = [], 0, len(cols)
    while i < W:
        if cols[i]:
            j = i
            while j < W and cols[j]: j += 1
            runs.append([i, j]); i = j
        else: i += 1
    figs = []
    for s, e in runs:                                    # join slivers closer than 6 px
        if figs and s - figs[-1][1] < 6: figs[-1][1] = e
        else: figs.append([s, e])
    figs = [f for f in figs if fg[:, f[0]:f[1]].sum() > 500]
    gaps = [figs[k + 1][0] - figs[k][1] for k in range(len(figs) - 1)]
    hs, feet = [], []
    for s, e in figs:
        ys = np.where(fg[:, s:e].any(1))[0]; hs.append(int(ys.max() - ys.min())); feet.append(int(ys.max()))
    res = {
        'figures': len(figs), 'expected': n,
        'min_gap_px': min(gaps) if gaps else None,
        'height_min_max': (min(hs), max(hs)) if hs else None,
        'feet_y_min_max': (min(feet), max(feet)) if feet else None,
        'green_background_purity': round(bg_pure, 3),
        'touches_edge': bool(fg[:, :2].any() or fg[:, -2:].any() or fg[:2].any() or fg[-2:].any()),
    }
    fails = []
    if len(figs) != n: fails.append('frame count wrong or figures touching (need visible green gap between every frame)')
    if gaps and min(gaps) < 12: fails.append('frames too close (gap < 12 px)')
    if hs and max(hs) / max(1, min(hs)) > (1.25 if strict_feet else 1.8): fails.append('character size changes too much between frames')
    if strict_feet and feet and max(feet) - min(feet) > 40: fails.append('feet not on one ground line')
    if bg_pure < 0.97: fails.append('background is not flat pure green (shadow/gradient/glow?)')
    if res['touches_edge']: fails.append('something touches the image border')
    print(path, res)
    print('PASS' if not fails else 'FAIL: ' + '; '.join(fails))
    return not fails

if __name__ == '__main__':
    qc(sys.argv[1], int(sys.argv[2]), len(sys.argv) > 3 and sys.argv[3] == 'loop')
