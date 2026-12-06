"""色面コマのステッカーポップ：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a2・m1〜m4・c1・f1〜f4）。
- 白地を縁から抜き、外周に太い黒線（シールの縁）を足す。影は HTML 側で右下へずらす。
- 閉じた白（ドーナツの穴など）は、指定した点から地の色に近い所だけ抜く。
"""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save_rgba, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)
INK = hx('#120C14')


def edge_bg(mask):
    lab, _ = nd.label(mask)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(edge))


def sticker(name, out, thr=.93, px=7, box=None, seeds=(), keep_big=True, shadow=False):
    a = load(ART / f'{name}.png')
    if box:
        h, w = a.shape[:2]
        a = a[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)]
    ref = np.median(np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3)]), 0)
    near = np.abs(a - ref).max(2) < (1 - thr)
    if shadow:   # 床に落ちた灰色の影（彩度が低く、下の方）も地として抜く
        sat = a.max(2) - a.min(2)
        L = a.mean(2)
        sh = (sat < .06) & (L > .25) & (L < .97)
        sh[:int(a.shape[0] * .6)] = False
        near |= sh
    bg = edge_bg(nd.binary_erosion(near, iterations=1, border_value=1))
    bg = nd.binary_dilation(bg, iterations=2, mask=near)
    for sx, sy in seeds:                                    # 閉じた白（穴）
        lab, _ = nd.label(near)
        i = lab[int(sy * a.shape[0]), int(sx * a.shape[1])]
        if i:
            bg |= nd.binary_dilation(lab == i, iterations=2)
    fg = ~bg
    if keep_big:
        lab, n = nd.label(fg)
        sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
        fg = np.isin(lab, np.where(sizes > sizes.max() * .02)[0] + 1)
    fg = nd.binary_opening(fg, iterations=1)
    # 外周の太い黒線：元の切り抜きを円で膨らませた分
    pad = px * 2 + 4
    A = np.pad(fg, pad)
    rgb = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), constant_values=1)
    yy, xx = np.ogrid[-px:px + 1, -px:px + 1]
    ring = nd.binary_dilation(A, structure=xx * xx + yy * yy <= px * px)
    al_in = nd.gaussian_filter(A.astype(np.float32), .6)
    al = nd.gaussian_filter(ring.astype(np.float32), .7)
    col = INK + (rgb - INK) * al_in[..., None]
    ys, xs = np.where(al > .05)
    sl = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    save_rgba(col[sl], al[sl], G / f'{out}.png')


sticker('a2', 'a_girl', .955, 7)
for m in ('m1', 'm2', 'm3', 'm4'):
    sticker(m, m, .955, 7, shadow=(m == 'm2'))
sticker('c1', 'c_girl', .955, 7)
sticker('f1', 'f_soda', .96, 7)
sticker('f2', 'f_donut', .96, 7, seeds=[(.5, .5)])
sticker('f3', 'f_cake', .97, 7, box=(238 / 1024, 0, 806 / 1024, 1))
sticker('f4', 'f_clock', .96, 6, shadow=True)
print('ok')
